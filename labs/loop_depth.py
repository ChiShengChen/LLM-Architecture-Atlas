"""Full-depth, small-width Nanbeige 4.2 exercise. No weights or downloads.

python labs/loop_depth.py
Clone the tiny 22-layer stack, test output equality, then test that the gradient
of each shared tensor is the sum of the two unshared gradients. Only the second
copy is perturbed at the end. This is an algebra check, not a quality claim.
"""
from copy import deepcopy
from pathlib import Path
import json
import sys

import torch
from torch import nn
from torch.nn import functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atlas import MODELS, kv_bytes

C = MODELS["nanbeige-42"]["config"]
SCALE = 32
D, H, KV = C["width"]//SCALE, C["q"], C["kv"]
HD, FF = C["head"]//SCALE, C["ff"]//SCALE


def rope(z):
    pos = torch.arange(z.shape[-2], dtype=z.dtype)
    freq = 70_000_000.0 ** (-torch.arange(0, HD, 2, dtype=z.dtype)/HD)
    phase = torch.outer(pos, freq)
    u, v = z.chunk(2, -1)
    return torch.cat((u*phase.cos()-v*phase.sin(), u*phase.sin()+v*phase.cos()), -1)


class Layer(nn.Module):
    def __init__(self):
        super().__init__()
        self.n1, self.n2 = nn.RMSNorm(D, eps=1e-5), nn.RMSNorm(D, eps=1e-5)
        self.q = nn.Linear(D, H*HD, bias=False)
        self.kv = nn.Linear(D, KV*HD*2, bias=False)
        self.out = nn.Linear(H*HD, D, bias=False)
        self.up = nn.Linear(D, 2*FF, bias=False)
        self.down = nn.Linear(FF, D, bias=False)

    def forward(self, x):
        b, t, _ = x.shape
        h = self.n1(x)
        q = rope(self.q(h).view(b, t, H, HD).transpose(1,2))
        k, v = self.kv(h).view(b,t,2,KV,HD).permute(2,0,3,1,4)
        k, v = (a.repeat_interleave(H//KV, 1) for a in (rope(k), v))
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.out(y.transpose(1,2).reshape(b,t,-1))
        gate, u = self.up(self.n2(x)).chunk(2,-1)
        return x + self.down(F.silu(gate)*u)


def experiment():
    torch.manual_seed(42)
    torch.set_num_threads(1)
    stack = nn.Sequential(*[Layer() for _ in range(C["layers"])]).double()
    copies = [deepcopy(stack) for _ in range(C["passes"])]
    norm = nn.RMSNorm(D, eps=1e-5).double()
    embed, head = nn.Embedding(67,D).double(), nn.Linear(D,67,bias=False).double()
    ids = torch.arange(9)[None]

    def predict(blocks):
        x = embed(ids)
        for block in blocks:
            x = norm(block(x))
        return head(x)

    tied = predict([stack]*C["passes"])
    free = predict(copies)
    torch.testing.assert_close(tied, free)
    tied.square().mean().backward()
    free.square().mean().backward()
    err = 0.
    for p, *parts in zip(stack.parameters(), *(x.parameters() for x in copies)):
        g = sum(a.grad for a in parts)
        torch.testing.assert_close(p.grad, g, atol=1e-10, rtol=1e-7)
        err = max(err, (p.grad - g).abs().max().item())
    with torch.no_grad():
        copies[1][0].down.weight[0,0] += .2
        drift = (predict(copies)-tied).abs().max().item()
    assert drift > 0
    params = sum(p.numel() for p in stack.parameters())
    count = C["layers"]*C["passes"]
    return dict(physical_blocks=len(stack), block_calls=count,
                query_heads=H, kv_heads=KV, toy_head_width=HD,
                toy_shared_stack_parameters=params, toy_untied_stack_parameters=params*len(copies),
                equal_before_perturbation=True, max_gradient_sum_error=err,
                max_logit_change_after_perturbation=drift,
                reference_full_separate_kv_GiB=kv_bytes(C,C["limit"])*count/2**30)


if __name__ == "__main__":
    print(json.dumps(experiment(),indent=2))
