"""Tiny, inspectable mathematical operators. Shapes are [batch, time, width].
All paths run on CPU. These teaching operators favor clarity over kernel efficiency.
"""
import math
import torch
from torch import nn
from torch.nn import functional as F

D = 24

class RMS(nn.Module):
    def __init__(self, d=D):
        super().__init__()
        self.gain = nn.Parameter(torch.ones(d))

    def forward(self, x):
        return self.gain * x * torch.rsqrt(x.square().mean(-1, keepdim=True) + 1e-6)


def rotate(x, fraction=1.0):
    # Rotate adjacent channel pairs. For visual inputs this is a 1-D surrogate.
    t, d = x.shape[-2:]
    width = 2 * max(1, int(d * fraction / 2))
    angle = torch.outer(torch.arange(t, dtype=x.dtype),
                        10000.0 ** (-torch.arange(0, width, 2) / width))
    a, b = x[..., :width:2], x[..., 1:width:2]
    pair = torch.stack((a * angle.cos() - b * angle.sin(),
                        b * angle.cos() + a * angle.sin()), -1)
    return torch.cat((pair.flatten(-2), x[..., width:]), -1)


def mask(t, causal=True, window=None):
    i = torch.arange(t)
    delta = i[:, None] - i
    valid = delta >= 0 if causal else torch.ones_like(delta, dtype=torch.bool)
    return valid if window is None else valid & (delta.abs() < window)


def block_screen(scores, valid, block, k):
    """Select whole blocks *after* masking, so future keys never affect selection."""
    t = scores.size(-1)
    s = scores.masked_fill(~valid, -torch.inf)
    padded = F.pad(s, (0, (-t) % block), value=-torch.inf)
    maxima = padded.unflatten(-1, (-1, block)).amax(-1)
    idx = maxima.topk(min(k, maxima.size(-1)), -1).indices
    chosen = torch.zeros_like(maxima, dtype=torch.bool).scatter_(-1, idx, True)
    return chosen.repeat_interleave(block, -1)[..., :t] & valid


class Attention(nn.Module):
    def __init__(self, m, mode="full", *, causal=True, pos=None):
        super().__init__()
        c = m["config"]
        self.name, self.mode, self.causal = m["id"], mode, causal
        self.pos = m["pos"] if pos is None else pos
        self.latent = bool(c.get("latent")) and mode != "delta"
        self.qnorm = "QK-norm" in m["mixer"] or m["kind"] == "muse"
        # Preserve real query-to-KV grouping where tractable, even if H*d != D.
        g = c.get("q", 4) // c.get("kv", c.get("q", 4))
        self.hkv = 1 if c.get("kv") == 1 or self.latent or g >= 12 else (4 if g == 1 else 2)
        self.h = 4 if self.latent else self.hkv * g
        self.d = 8
        self.q = nn.Linear(D, self.h * self.d, bias=False)
        n = self.h if self.latent else self.hkv
        self.compress = nn.Linear(D, 6, bias=False) if self.latent else nn.Identity()
        self.kv = nn.Linear(6 if self.latent else D, 2*n*self.d, bias=False)
        self.pos_key = nn.Linear(D, self.d, bias=False)
        self.out = nn.Linear(self.h * self.d, D, bias=False)
        self.index = nn.Linear(D, 8, bias=False)
        self.relative = nn.Embedding(9, self.h)
        self.sink = nn.Parameter(torch.zeros(self.h)) if m["kind"] == "oss" else None
        self.gate = nn.Linear(D, D) if m["kind"] in {"muse", "delta", "qsa", "kdsa", "kda"} else None

    def forward(self, x, memory=None):
        b, t, _ = x.shape
        src = x if memory is None else memory
        n = src.shape[1]
        q = self.q(x).view(b, t, self.h, self.d).transpose(1, 2)
        z = self.compress(src)
        k, v = self.kv(z).view(b, n, 2, -1, self.d).permute(2, 0, 3, 1, 4)
        k = k.repeat_interleave(self.h // k.shape[1], dim=1)
        v = v.repeat_interleave(self.h // v.shape[1], dim=1)
        if self.qnorm:
            q, k = (F.rms_norm(a, (self.d,)) for a in (q, k))
        if self.mode == "unified":
            v = k
        if self.latent and "NoPE" not in self.pos:
            # A separate rotary component, shared across the key heads.
            k = torch.cat((k, rotate(self.pos_key(src)[:, None]).expand(-1, self.h, -1, -1)), -1)
            q = torch.cat((q, rotate(q)), -1)
        elif "RoPE" in self.pos and self.mode != "nope":
            frac = 0.25 if "25%" in self.pos or self.name == "gpt-j" else (0.5 if "partial" in self.pos else 1)
            q, k = rotate(q, frac), rotate(k, frac)
        logits = q @ k.transpose(-1, -2) / math.sqrt(q.shape[-1])
        dist = torch.arange(t)[:, None] - torch.arange(n) + (n-t if self.causal else 0)
        if self.pos == "ALiBi":
            slopes = 2.0 ** (-8*torch.arange(1, self.h+1)/self.h)
            logits = logits - slopes[:, None, None]*dist.abs()
        if self.pos in {"bucket bias", "relative"}:
            logits = logits + self.relative(dist.clamp(-4, 4)+4).permute(2, 0, 1)
        if self.name == "gemma-2":
            logits = 50 * (logits/50).tanh()
        ok = dist >= 0 if self.causal else torch.ones_like(dist, dtype=torch.bool)
        if self.mode == "local":
            ok = ok & (dist.abs() < 4)
        if self.mode in {"sparse", "block", "compressed"}:
            scores = self.index(x)[:, None] @ self.index(src)[:, None].transpose(-1, -2)
            ok = block_screen(scores, ok, 1 if self.mode == "sparse" else 2, 2)
        if self.mode == "compressed":
            # Causal two-token means as a proxy for learned long-range compression.
            # Only finished pairs are visible, plus an uncompressed local window.
            upto = 2 * (n // 2)
            kc, vc = (a[..., :upto, :].unflatten(-2, (-1, 2)).mean(-2) for a in (k, v))
            long = (q @ kc.transpose(-1, -2)) / math.sqrt(q.shape[-1])
            okc = ok[..., 1::2] & (dist[:, 1::2] >= 2)
            local = (dist >= 0) & (dist < 3)
            ok = torch.cat((local.expand_as(ok), okc), -1)
            logits = torch.cat((logits, long), -1)
            v = torch.cat((v, vc), -2)
        logits = logits.masked_fill(~ok, -torch.inf)
        if self.sink is not None:
            s = self.sink.view(1, -1, 1, 1).expand(b, -1, t, -1)
            logits = torch.cat((logits, s), -1)
            v = F.pad(v, (0, 0, 0, 1))
        weights = logits.softmax(-1)
        self.last_weights = weights.detach()
        y = self.out((weights @ v).transpose(1, 2).reshape(b, t, -1))
        return y if self.gate is None else y * self.gate(x).sigmoid()


class MLP(nn.Module):
    def __init__(self, activation, d=D):
        super().__init__()
        self.act = activation
        self.up, self.gate, self.down = nn.Linear(d, 2*d), nn.Linear(d, 2*d), nn.Linear(2*d, d)

    def forward(self, x):
        a = self.up(x)
        if self.act == "ReLU":
            return self.down(a.relu())
        if self.act == "Squared ReLU":
            return self.down(a.relu().square())
        if self.act == "GELU":
            return self.down(F.gelu(a))
        g = self.gate(x)
        if self.act == "Gated MLP":
            return self.down(F.silu(g.clamp(max=7)) * (1 + a.clamp(-7, 7)))
        # SiTU / unspecified gated variants use a SwiGLU proxy.
        return self.down((F.gelu(g) if self.act == "GeGLU" else F.silu(g)) * a)


class Experts(nn.Module):
    """Actually dispatch selected rows. No capacity drop or balancing loss."""
    def __init__(self, m):
        super().__init__()
        c = m["config"]
        self.k, n = c["top"], min(c["experts"], max(8, c["top"]*2))
        d = 12 if m["kind"] in {"latent","kdsa"} or m["id"] == "kimi-k3" else D
        self.enter = nn.Identity() if d == D else nn.Linear(D, d)
        self.leave = nn.Identity() if d == D else nn.Linear(d, D)
        self.router = nn.Linear(D, n)
        self.bank = nn.ModuleList(MLP(m["act"], d) for _ in range(n))
        shared = c.get("shared", int(m["id"] == "gemma-4-moe"))
        self.shared = nn.ModuleList(MLP(m["act"]) for _ in range(shared))

    def forward(self, x):
        rows = x.flatten(0, 1)
        h = self.enter(rows)
        prob = self.router(rows).softmax(-1)
        w, idx = prob.topk(self.k, dim=-1)
        if self.k > 1:
            w = w / w.sum(-1, keepdim=True)
        self.picks, self.weights = idx.detach(), w.detach()
        result = torch.zeros_like(h)
        for j, expert in enumerate(self.bank):
            row, slot = torch.where(idx == j)
            if row.numel():
                result = result.index_add(0, row, w[row, slot, None] * expert(h[row]))
        return self.leave(result).view_as(x) + sum(branch(x) for branch in self.shared)


def delta_scan(q, k, v, decay, beta, state=None):
    """Gated delta rule. A per-key decay gives a KDA-like teaching variant."""
    if state is None:
        state = q.new_zeros(q.size(0), k.size(-1), v.size(-1))
    ys = []
    for i in range(q.shape[1]):
        key = k[:, i, None, :]
        state = decay[:, i, :, None] * state
        error = v[:, i, None, :] - key @ state
        state = state + beta[:, i, :, None] * (key.transpose(1, 2) @ error)
        ys.append(q[:, i, None, :] @ state)
    return torch.cat(ys, dim=1), state


class Recurrent(nn.Module):
    def __init__(self, mode):
        super().__init__()
        self.mode = mode
        self.proj = nn.Linear(D, D*5)
        self.filter = nn.Conv1d(D, D, 3, groups=D)
        self.out = nn.Linear(D, D)

    def forward(self, x):
        b, t, d = x.shape
        q, k, v, a, g = self.proj(x).chunk(5, -1)
        if self.mode == "conv":
            z = self.filter(F.pad((k*v).transpose(1, 2), (2, 0))).transpose(1, 2)
            return self.out(q * z)
        if self.mode in {"delta", "kda", "rw7"}:
            if self.mode == "rw7":
                k = k + F.pad(k[:, :-1], (0, 0, 1, 0))
            decay = (a[..., :1] if self.mode == "delta" else a).sigmoid()
            y, _ = delta_scan(q, F.normalize(k, dim=-1), v, decay, g[..., :1].sigmoid())
            return self.out(y)
        if self.mode == "rw4":
            # Exponential weighted KV with a token shift. Short sequences only.
            k = (k + F.pad(k[:, :-1], (0, 0, 1, 0))).clamp(-8, 8).exp()
            num, den, ys = 0, 0, []
            for i in range(t):
                num = .8*num + k[:, i]*v[:, i]
                den = .8*den + k[:, i]
                ys.append(q[:, i].sigmoid()*num/den)
            return self.out(torch.stack(ys, 1))
        u = F.silu(self.filter(F.pad(q.transpose(1, 2), (2, 0))).transpose(1, 2))
        if self.mode == "ssd":
            # A scalar decay per head. Explicit matrix form, not the fast kernel.
            log_a = F.logsigmoid(a[..., 0]).cumsum(1)
            dec = (log_a[:, :, None] - log_a[:, None, :]).masked_fill(~mask(t), -torch.inf)
            y = ((v @ k.transpose(1, 2))*dec.exp()) @ u
        else:
            # Diagonal selective state, four state coordinates per channel.
            s = x.new_zeros(b, d, 4)
            ys = []
            for i in range(t):
                s = a[:, i, :, None].sigmoid()*s + u[:, i, :, None]*k[:, i, None, :4]
                ys.append((v[:, i, None, :4]*s).sum(-1))
            y = torch.stack(ys, 1)
        return self.out(y * F.silu(g))
