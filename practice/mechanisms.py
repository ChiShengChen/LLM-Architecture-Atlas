"""Small deterministic proofs by example. No weights, network or recordings."""
import json
import math
import torch
import torch.nn.functional as F


def examples():
    rng = torch.Generator().manual_seed(42)
    def rand(*shape):
        return torch.randn(*shape, generator=rng, dtype=torch.float64)
    out = {}
    # Grouped KV. Refuse a non-integral grouping. Expand only in the reference.
    q, k, v = rand(2,6,7,4), rand(2,2,7,4), rand(2,2,7,4)
    g = q.shape[1] // k.shape[1]
    assert q.shape[1] == k.shape[1]*g
    scores = q.unflatten(1,(2,g)) @ k.unsqueeze(2).transpose(-1,-2) / 2
    grouped = (scores.softmax(-1) @ v.unsqueeze(2)).flatten(1,2)
    explicit = F.scaled_dot_product_attention(q,k.repeat_interleave(g,1),v.repeat_interleave(g,1))
    torch.testing.assert_close(grouped,explicit)
    out["gqa"] = {"max_error":(grouped-explicit).abs().max().item(),"cache_ratio":1/g}
    # Both queries are rotated by the same offset.
    def rotate(x, t):
        a, b = x.chunk(2, dim=-1)
        return torch.cat([a*math.cos(t)-b*math.sin(t),a*math.sin(t)+b*math.cos(t)],-1)
    a,b = rand(8),rand(8)
    out["rope_shared_offset_error"] = abs(((rotate(a,3) @ rotate(b,5))-(rotate(a,8) @ rotate(b,10))).item())
    x = rand(12).requires_grad_()
    out["norm"] = {"ln_shift":(F.layer_norm(x,(12,))-F.layer_norm(x+3,(12,))).norm().item(),
                   "rms_shift":(F.rms_norm(x,(12,))-F.rms_norm(x+3,(12,))).norm().item()}
    A,B,C = rand(20,12),rand(20,12),rand(12,20)
    y = C @ (F.silu(A@x)*(B@x))
    out["swiglu_input_gradient_norm"] = torch.autograd.grad(y.sum(),x)[0].norm().item()
    out["moe"] = {"top1_load":torch.tensor([[4.,2.,1.]]*12).argmax(-1).bincount(minlength=3).tolist()}
    # Unroll a causal, unnormalised positive-kernel attention and a diagonal state.
    q,k,v = rand(8,4).exp(),rand(8,4).exp(),rand(8,3)
    s, hist = torch.zeros(4,3,dtype=q.dtype), []
    for qi,ki,vi in zip(q,k,v):
        s = s + ki[:,None]*vi
        hist.append(qi@s)
    out["linear_attention_error"] = (torch.stack(hist)-(q@k.T).tril()@v).abs().max().item()
    decay = torch.sigmoid(rand(3))
    h = torch.zeros_like(decay)
    for u in v:
        h = decay*h + u
    out["ssm_scan_error"] = (h-(decay**torch.arange(7,-1,-1)[:,None]*v).sum(0)).abs().max().item()
    # Uniform collapse minimises plain matching but gives a chance-level NCE loss.
    pairs = F.normalize(rand(16,24),dim=-1)
    def nce(z):
        return F.cross_entropy(z@z.T/.2,torch.arange(len(z))).item()
    out["collapse"] = {"infonce":nce(pairs), "flat_infonce":nce(torch.ones_like(pairs)),
                       "flat_mse": F.mse_loss(pairs*0,pairs*0).item()}
    x0,x1 = rand(12),rand(12)
    t = .35
    xt = (1-t)*x0+t*x1
    out["flow_endpoint_error"] = (xt+(1-t)*(x1-x0)-x1).abs().max().item()
    # Matrix log of an SPD feature is invariant to a common time permutation.
    x = rand(5,16)
    def spd_log(z):
        z = z-z.mean(-1,keepdim=True)
        w,u = torch.linalg.eigh(z @ z.T/15+.001*torch.eye(5,dtype=z.dtype))
        return (u * w.log()) @ u.T
    out["spd_time_reversal_error"] = (spd_log(x)-spd_log(x.flip(1))).abs().max().item()
    return out


if __name__ == "__main__":
    print(json.dumps(examples(),indent=2))
