"""Small mechanism demos. One representative cycle, not full checkpoints."""
import torch
from torch import nn
from torch.nn import functional as F
from . import VISION, kv_bytes
from .layers import D, RMS, Attention, MLP, Experts, Recurrent

def schedule(m):
    kind, name = m["kind"], m["id"]
    if kind == "ssm":
        return ["ssd" if name == "mamba-2" else "ssm"]
    if kind in {"rw4","rw7"}:
        return [kind]
    if kind == "hybrid":
        return ["ssm"]*4 + ["full"] + ["ssm"]*3
    if kind == "nemotron":
        return ["ssd", "expert", "ssd", "expert", "ssd", "full", "expert"]
    if kind == "conv":
        return ["conv", "conv", "full"]
    if kind in {"kda", "delta", "qsa", "kdsa"}:
        return (["delta"] if kind in {"delta", "qsa"} else ["kda"])*3 + [
            {"qsa":"block", "kdsa":"sparse"}.get(kind, "full")]
    if kind == "block":
        return ["full", "block"] if name == "minimax-m3" else ["block"]
    if kind in {"dsa", "latent", "subloop"}:
        return ["sparse"]
    if kind == "csa":
        return ["compressed"]
    if kind == "ced":
        return ["full", "compressed"]
    if kind == "nope":
        return (["local"] if name == "llama-4" else ["full"])*3 + ["nope"]
    if name == "mistral":
        return ["local"]
    if name == "gpt-3" or kind == "oss" or name == "gemma-2":
        return ["local","full"]
    if name.startswith(("gemma-3", "gemma-4")):
        return ["local"]*5 + ["unified" if name.startswith("gemma-4") else "full"]
    if kind == "loop":
        return ["full"]*2
    if name == "switch":
        return ["full", "full"]
    return ["full"]


class Block(nn.Module):
    def __init__(self, m, mode, i, *, encoder=False, decoder=False):
        super().__init__()
        self.kind, self.name, self.mode = m["kind"], m["id"], mode
        self.post = self.kind in {"enc", "post", "xl"} or self.name == "bart"
        norm = nn.LayerNorm if self.post or self.kind in {"preln","parallel","rw4","rw7"} else RMS
        self.n1, self.n2 = norm(D), norm(D)
        self.aout, self.fout = (RMS(), RMS()) if self.kind in {"sandwich","branch"} else (nn.Identity(), nn.Identity())
        self.pre = not self.post and self.kind != "branch"
        if mode in {"rw4","rw7","delta","ssm","ssd","conv","kda"}:
            self.mix = Recurrent(mode)
        elif mode == "expert":
            self.mix = Experts(m)
        else:
            causal = self.kind not in {"enc","diffusion"} and not encoder
            self.mix = Attention(m, mode, causal=causal)
        self.cross = Attention(m, causal=False, pos="none") if decoder else None
        self.cn = norm(D)
        has_experts = "experts" in m["config"]
        if self.name in {"jamba", "switch", "minimax-m3"}:
            has_experts = i % 2 != 0
        self.ff = None if self.kind in {"ssm","nemotron"} else (Experts(m) if has_experts else MLP(m["act"]))
        self.gated = self.kind in {"muse","qsa"}
        if self.gated:
            self.write = nn.Linear(D, 1)

    def forward(self, x, memory=None):
        base = self.n1(x) if self.pre else x
        if self.kind in {"ced", "xl"} and memory is not None:
            z = self.mix(base, memory)
        else:
            z = self.mix(base)
        if self.kind == "parallel":
            return x + z + self.ff(self.n2(x) if self.name in {"pythia","gpt-neox"} else base)
        if self.gated:
            z = z * self.write(base).sigmoid()
        x = x + self.aout(z)
        if self.post:
            x = self.n1(x)
        if self.cross is not None:
            x = x + self.cross(self.cn(x) if self.pre else x, memory)
            if self.post:
                x = self.cn(x)
        if self.ff is None:
            return x
        x = x + self.fout(self.ff(self.n2(x) if self.pre else x))
        return self.n2(x) if self.post else x


class Tiny(nn.Module):
    vocab = 67

    def __init__(self, m):
        super().__init__()
        self.m, self.modes = m, schedule(m)
        self.kind, self.name = m["kind"], m["id"]
        self.passes = m["config"].get("passes", 1)
        self.embedding = nn.Embedding(self.vocab, 6 if self.name == "albert" else D)
        self.adapt = nn.Linear(6, D) if self.name == "albert" else nn.Identity()
        self.abs = nn.Embedding(256, D) if m["pos"] == "learned" else None
        self.patches = nn.Linear(5, D) if self.name in VISION else None
        self.grams = nn.Embedding(97, D) if self.kind in {"qsa","ced"} else None
        self.bn = nn.LayerNorm(D) if self.name == "bloom" else nn.Identity()
        seq = self.kind == "seq"
        self.stack = nn.ModuleList(Block(m, mode, i, encoder=seq)
                                   for i, mode in enumerate(self.modes))
        self.decoder = nn.ModuleList(Block(m, mode, i, decoder=True)
                                     for i, mode in enumerate(self.modes)) if seq else None
        if self.kind in {"enc","post","xl"} or self.name == "bart":
            self.final = nn.Identity()
        elif self.kind in {"preln","parallel","rw4","rw7"}:
            self.final = nn.LayerNorm(D)
        else:
            self.final = RMS()
        self.lm = nn.Linear(D, self.vocab, bias=False)
        if self.name in {"gpt-1","gpt-2","smollm-3","t5","gemma","gemma-2","gemma-3","gemma-4","gemma-4-moe"}:
            self.lm.weight = self.embedding.weight

    def embed(self, ids):
        x = self.adapt(self.embedding(ids))
        if self.abs is not None:
            x = x + self.abs(torch.arange(ids.size(1)))
        if self.grams is not None:
            prev = F.pad(ids[:, :-1], (1, 0))
            x = x + self.grams((prev*31+ids) % 97)
        return self.bn(x)

    def forward(self, ids, source=None, patches=None):
        x = self.embed(ids)
        if self.decoder is not None:
            if source is None:
                raise ValueError("Provide source tokens")
            h = self.embed(source)
            for layer in self.stack:
                h = layer(h)
            memory = self.final(h)
            for layer in self.decoder:
                x = layer(x, memory)
            return self.lm(self.final(x))
        if self.patches is not None and patches is not None:
            x = torch.cat((self.patches(patches), x), dim=1)
        for _ in range(self.passes):
            for i, layer in enumerate(self.stack):
                if self.kind == "ced" and i == 1:
                    # Decoder attends causally to encoder memory, not bidirectionally.
                    memory = x
                    x = layer(self.embed(ids) if patches is None else x, memory)
                elif self.kind == "xl":
                    prefix = x[:, :4].detach()
                    x = torch.cat((layer(x[:, :4]), layer(x[:, 4:], torch.cat((prefix, x[:, 4:]), 1))), 1)
                else:
                    x = layer(x)
            if self.kind == "loop":
                x = self.final(x)
        if self.kind != "loop":
            x = self.final(x)
        return self.lm(x[:, -ids.size(1):])


def exercise(m, seed=7, length=12):
    torch.manual_seed(seed)
    net = Tiny(m).eval()
    ids = torch.randint(1, net.vocab, (1, length))
    src = torch.randint(1, net.vocab, (1, 7)) if net.decoder is not None else None
    patches = torch.randn(1, 3, 5) if net.patches is not None else None
    if net.kind in {"enc","diffusion"}:
        ids[:, length//2] = 0
    calls = []
    hooks = [layer.register_forward_hook(lambda obj, args, out: calls.append(id(obj))) for layer in net.stack]
    with torch.no_grad():
        y = net(ids, src, patches)
        for handle in hooks:
            handle.remove()
        changed = ids.clone()
        changed[:, -1] = (ids[:, -1] + 1) % net.vocab
        delta = (y[:, :-1] - net(changed, src, patches)[:, :-1]).abs().max().item()
        if not torch.isfinite(y).all():
            raise ValueError(m["id"])
        report = dict(kind="tiny random weights", input=list(ids.shape), output=list(y.shape),
                      cycle=net.modes, stack_calls=len(calls), unique_blocks=len(set(calls)),
                      passes=net.passes, parameters=sum(p.numel() for p in net.parameters()),
                      earlier_logit_change=round(delta, 7))
        if net.kind not in {"enc","diffusion"} and delta > 1e-5:
            raise AssertionError((m["id"], "causal leakage", delta))
        if src is not None:
            report["source_effect"] = round((y-net(ids, src.flip(1), patches)).abs().max().item(), 6)
            report["decoder_blocks"] = len(net.decoder)
        if patches is not None:
            report["patch_effect"] = round((y-net(ids, src, torch.zeros_like(patches))).abs().max().item(),6)
        if net.kind == "diffusion":
            z = ids.clone()
            z[:, -4:] = 0
            counts = [int((z == 0).sum())]
            while (z == 0).any():
                p = net(z).softmax(-1)[..., 1:]
                score, token = p.max(-1)
                j = score.masked_fill(z != 0, -1).argmax(-1).item()
                z[0, j] = token[0, j]+1
                counts.append(int((z == 0).sum()))
            report["mask_counts"] = counts
        for layer in net.modules():
            if isinstance(layer, Experts):
                report["tiny_router"] = dict(top=layer.k, bank=len(layer.bank),
                                             selected=int(layer.picks.unique().numel()))
                break
    c = m["config"]
    if "kv" in c and "head" in c:
        report["reference_KV_bytes_1_call_512_tokens_fp16"] = kv_bytes(c, 512)
    if c.get("passes"):
        report["reference_shared_segment_visits"] = c.get("repeated", c.get("layers"))*net.passes
        if "repeated" in c:
            report["reference_total_visits"] = c["prefix"] + report["reference_shared_segment_visits"] + c["suffix"]
    return report
