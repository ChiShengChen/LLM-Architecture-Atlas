"""Tiny causal byte transformers. No pretrained layers, cross-split windows or tuned checkpoints."""
import argparse
import json
import math
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import numpy as np
import torch
from torch import nn
import torch.nn.functional as F

from bench.core import DATA, WORK, environment
from .protocol import (WIDTHS, SEEDS, STEPS, CONTEXT, BATCH, TOKENS, EVAL_BLOCKS,
                       parameters, inputs)
from bench.fetch import fetch


class Block(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3*d, bias=False)
        self.proj = nn.Linear(d, d, bias=False)
        self.mlp = nn.Sequential(nn.Linear(d, 4*d, bias=False), nn.GELU(),
                                 nn.Linear(4*d, d, bias=False))

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.ln1(x)).reshape(b, t, 3, d//16, 16).permute(2, 0, 3, 1, 4)
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.proj(a.transpose(1, 2).reshape(b, t, d))
        return x + self.mlp(self.ln2(x))


class Decoder(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.tokens = nn.Embedding(256, d)
        self.pos = nn.Parameter(torch.randn(CONTEXT, d)*.02)
        self.net = nn.Sequential(Block(d), Block(d), nn.LayerNorm(d))
        nn.init.normal_(self.tokens.weight, std=.02)
        if sum(p.numel() for p in self.parameters()) != parameters(d):
            raise ValueError("Architecture drift")

    def forward(self, x):
        h = self.tokens(x) + self.pos[:x.size(1)]
        return F.linear(self.net(h), self.tokens.weight)


def blocks(raw, count, seed):
    # Disjoint 65-byte windows, including both the first context and final target.
    n = len(raw)//(CONTEXT+1)
    if count > n:
        raise ValueError("Need more input bytes")
    order = np.random.default_rng(seed).permutation(n)[:count]
    byte = np.frombuffer(raw, dtype=np.uint8)[:n*(CONTEXT+1)].reshape(n, -1)
    return torch.from_numpy(byte[order].astype('int64')), sha256(order.astype('<i8').tobytes()).hexdigest()


def dataset():
    import pyarrow.parquet as pq
    out, hashes = {}, {}
    for split, seed, count in (("train", 901, BATCH*max(STEPS)), ("validation", 902, EVAL_BLOCKS),
                               ("wiki", 903, EVAL_BLOCKS)):
        f = split + ".parquet"
        item = inputs()[f]
        fetch((f, item["url"], item["sha256"]), verify=True)
        raw = "\n".join(pq.read_table(DATA/f, columns=["text"])["text"].to_pylist()).encode()
        out[split], hashes[split] = blocks(raw, count, seed)
    return out, hashes


def loss(model, batch):
    scores = model(batch[:, :-1])
    return F.cross_entropy(scores.flatten(0, 1), batch[:, 1:].reshape(-1))


@torch.no_grad()
def measure(model, data):
    # Each block has the same number of targets.
    return math.fsum(loss(model, b).item()*len(b) for b in data.split(32))/len(data)


def setup():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)


def worker(job, schedule=STEPS):
    setup()
    d, seed = job
    torch.manual_seed(seed)
    data, hashes = dataset()
    m = Decoder(d)
    opt = torch.optim.AdamW(m.parameters(), lr=.002, weight_decay=.01, betas=(.9, .98))
    curve = []
    for step, batch in enumerate(data["train"].split(BATCH), 1):
        opt.zero_grad(set_to_none=True)
        train_loss = loss(m, batch)
        train_loss.backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        opt.step()
        if step in schedule:
            m.eval()
            dev = measure(m, data["validation"])
            row = dict(step=step, targets=step*TOKENS, validation_nll=dev)
            if step == STEPS[-1]:
                row["test_nll"] = measure(m, data["wiki"])
            curve.append(row)
            m.train()
            if step == max(schedule):
                break
            print(f"d={d} seed={seed} step={step} validation={dev:.5f}", flush=True)
    return dict(width=d, seed=seed, parameters=parameters(d), indices=hashes, curve=curve)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, 10))
    args = parser.parse_args()
    setup()
    jobs = [(d, s) for d in reversed(WIDTHS) for s in SEEDS]
    # Start clean worker processes even when the parent has loaded numerical libraries.
    import multiprocessing as mp
    with ProcessPoolExecutor(max_workers=args.jobs, mp_context=mp.get_context("spawn")) as pool:
        runs = list(pool.map(worker, jobs))
    hashes = [r.pop("indices") for r in runs]
    if any(h != hashes[0] for h in hashes):
        raise ValueError("Input order changed")
    res = dict(environment=environment(), context=CONTEXT, batch=BATCH, eval_blocks=EVAL_BLOCKS,
               index_sha256=hashes[0], runs=runs)
    WORK.mkdir(parents=True, exist_ok=True)
    dest = WORK/"byte.json"
    temp = dest.with_suffix(".tmp")
    temp.write_text(json.dumps(res, indent=2, allow_nan=False)+"\n")
    temp.replace(dest)
    print("Saved", dest)


if __name__ == "__main__":
    main()
