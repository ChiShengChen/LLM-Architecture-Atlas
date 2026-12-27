"""End-to-end compact EEGNet on the same within-person folds as bench.eeg."""
import time

import numpy as np
from scipy.signal import resample_poly
import torch
from braindecode.models import EEGNet
from .core import WORK, save, ci
from .eeg_features import read
from .eeg import PEOPLE, split, ba

EPOCHS = 16
SEED = 2026


def subject(db, person):
    cache = WORK / "mi_v1" / "eegnet16" / f"{db}{person:02d}.npz"
    cache.parent.mkdir(exist_ok=True, parents=True)
    if cache.exists():
        with np.load(cache, allow_pickle=False) as r:
            return float(r["score"]), int(r["params"])
    torch.manual_seed(SEED+person)
    x, hz, meta = read(db, person)
    y = torch.tensor(meta["y"], dtype=torch.long)
    _, tr, test = split(meta["person"], meta["run"], person)
    x = torch.tensor(resample_poly(x, 128, hz, axis=-1).copy(), dtype=torch.float32)
    mean, sd = x[tr].mean((0, 2), keepdim=True), x[tr].std((0, 2), keepdim=True)
    x = (x - mean) / sd.clamp_min(1e-5)
    net = EEGNet(n_chans=22, n_times=512, n_outputs=4 if db == "bnci" else 2,
                 F1=4, D=2, F2=8, kernel_length=64, batch_norm_momentum=.1,
                 final_layer_with_constraint=True)
    opt = torch.optim.Adam(net.parameters(), lr=.003)
    ix = torch.from_numpy(np.flatnonzero(tr))
    net.train()
    for epoch in range(EPOCHS):
        for row in ix[torch.randperm(len(ix))].split(32):
            loss = torch.nn.functional.cross_entropy(net(x[row]), y[row])
            if not torch.isfinite(loss):
                raise ArithmeticError("Nonfinite EEGNet loss")
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
    net.eval()
    with torch.inference_mode():
        logits = torch.cat([net(b) for b in x[test].split(32)])
        score = ba(y[test].numpy(), logits.argmax(1).numpy())
    params = sum(p.numel() for p in net.parameters())
    temp = cache.with_suffix(".tmp.npz")
    np.savez(temp, score=score, params=params)
    temp.replace(cache)
    return score, params


def main():
    torch.set_num_threads(1)
    results = dict(epochs=EPOCHS, base_seed=SEED)
    for db, n in PEOPLE.items():
        v = []
        for p in range(1, n+1):
            start = time.monotonic()
            score, params = subject(db, p)
            v.append(score)
            print(db, p, round(score, 4), round(time.monotonic()-start, 2), flush=True)
        results[db] = dict(parameters=params, within=dict(ba_ci=ci(v), by_subject=v))
    save("eegnet", results)


if __name__ == "__main__":
    main()
