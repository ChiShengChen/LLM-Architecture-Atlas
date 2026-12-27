"""Frozen evaluation protocols for complementary views. No raw examples are exported."""
import argparse
from io import BytesIO
import json
import numpy as np
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from bench.core import DATA, WORK, checkpoint, environment
from bench.tables import blocks
from bench.eeg_features import read, bands
from bench.ecg import descriptor, load_data

SEED = 2026
DRAWS = 5000
ARMS = ("a", "b", "joint", "wrong_b")


def summary(keys, outputs, unit, week=None):
    """Paired deltas in loss units. Preserve clusters when resampling."""
    loss = np.array([o[0] for o in outputs], dtype=float)
    score = np.array([o[1] for o in outputs], dtype=float)
    if (loss.shape != (len(ARMS), len(keys)) or loss.shape != score.shape or
        not np.isfinite(loss).all() or not np.isfinite(score).all()):
        raise ValueError("Missing or unpaired predictions")
    def diff(row):
        if week:
            return [float(v) for v in blocks(row.tolist(), week, draws=DRAWS)]
        rng = np.random.default_rng(SEED)
        # Mean of the same indices for each arm. Resample within class for CIFAR.
        if unit == "image":
            groups = [row[keys == i] for i in np.unique(keys)]
        else:
            groups = [row]
        sim = sum(rng.choice(g, (DRAWS, len(g))).sum(1) for g in groups) / len(keys)
        return [float(row.mean()), *np.quantile(sim, [.025, .975]).tolist()]
    return dict(units=len(keys), unit=unit, block=week, draws=DRAWS,
                loss=dict(zip(ARMS, loss.mean(1).tolist())),
                secondary=dict(zip(ARMS, score.mean(1).tolist())),
                a_minus_joint=diff(loss[0]-loss[2]), b_minus_joint=diff(loss[1]-loss[2]),
                wrong_minus_joint=diff(loss[3]-loss[2]))


def probs(logits):
    z = np.exp(logits-logits.max(axis=1, keepdims=True))
    return z/z.sum(axis=1, keepdims=True)


def classification(p, y):
    return ((p-np.eye(p.shape[1])[y])**2).sum(1), (p.argmax(1) == y).astype(float)


def normalized(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True).clip(min=1e-12)


def images():
    from PIL import Image
    import pyarrow.parquet as pq
    import torch
    from transformers import CLIPModel, CLIPImageProcessor, CLIPTokenizerFast
    from bench.vision import CLASSES
    p = checkpoint("wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M")
    model = CLIPModel.from_pretrained(p, local_files_only=True, use_safetensors=True).eval()
    proc = CLIPImageProcessor.from_pretrained(p, local_files_only=True)
    tok = CLIPTokenizerFast(tokenizer_file=str(p/"tokenizer.json"))

    def encode(file, n):
        d = pq.read_table(DATA/file)
        y = d["label"].to_numpy()
        ids = np.concatenate([np.flatnonzero(y == i)[:n] for i in range(10)])
        if len(ids) != 10*n:
            raise ValueError(file)
        rows = d.take(ids)["img"].to_pylist()
        vectors = []
        for i in range(0, len(rows), 16):
            x = [Image.open(BytesIO(t["bytes"])).convert("RGB") for t in rows[i:i+16]]
            pixels = proc(images=x, return_tensors="pt").pixel_values
            vectors.append(model.get_image_features(pixels).numpy())
        return normalized(np.vstack(vectors)), y[ids]

    with torch.inference_mode():
        t = tok(["a photo of a "+c for c in CLASSES], padding=True, return_tensors="pt")
        a = normalized(model.get_text_features(**t).numpy())
        train, classes = encode("cifar-train.parquet", 16)
        b = normalized(np.stack([train[classes == i].mean(0) for i in range(10)]))
        test, y = encode("images.parquet", 100)
        # A single frozen similarity scale across arms. Rotate all class assignments once.
        refs = [a, b, normalized(a+b), normalized(a+np.roll(b, 1, axis=0))]
        out = [classification(probs(10*(test @ r.T)), y) for r in refs]
        return summary(y, out, "image")


def regression_views(a, b, tr, te, wrong):
    """Four sets of [train, test] arrays. Reuse the joint fit for the last control."""
    joint = np.column_stack((a, b))
    return [(v[tr], v[te]) for v in [a, b, joint]] + [(None, np.column_stack((a[te], wrong)))]


def solve(views, labels, multi=False):
    """Fit each head once, then only corrupt B at test time."""
    for train, test in views:
        if train is not None:
            heads = [make_pipeline(StandardScaler(), LogisticRegression(C=.1, max_iter=1000))
                     .fit(train, target) for target in (labels.T if multi else [labels])]
        if multi:
            yield np.column_stack([m.predict_proba(test)[:, 1] for m in heads])
        else:
            yield heads[0].predict_proba(test)


def brain():
    rows = []
    for s in range(1, 10):
        x, rate, info = read("bnci", s)
        power = bands(x, rate)["power"].reshape(len(x), 2, 22)
        y, tr, te = info["y"], info["run"] == 0, info["run"] == 1
        a, b = power[:, 0], power[:, 1]
        views = regression_views(a, b, tr, te, np.roll(b[te], 1, axis=0))
        rows.append([(l.mean(), v.mean()) for l,v in
                     (classification(p, y[te]) for p in solve(views, y[tr]))])
        print("BCI", s, flush=True)
    return summary(range(9), np.array(rows).transpose(1, 2, 0), "person")


def heart():
    x, y, f = load_data()
    tr, te = f <= 8, f == 10
    a, b = descriptor(x[:, :6]), descriptor(x[:, 6:])
    views = regression_views(a, b, tr, te, np.roll(b[te], 1, axis=0))
    out = [(((p-y[te])**2).mean(1), np.abs(p-y[te]).mean(1)) for p in solve(views, y[tr], True)]
    return summary(range(te.sum()), out, "patient")


def series(db, select=None):
    x = np.loadtxt(DATA/(db+".csv"), delimiter=",", skiprows=1, usecols=range(1, 8))
    day = 24 if db[3]=="h" else 96
    h = 24
    # Identical target offsets, all history strictly before the forecast origin.
    origins = np.arange(day*2, 600*day-h+1, h)
    tr, te = origins+h <= 360*day, origins >= 480*day
    history = origins[:, None]-np.arange(day, 0, -1)
    target = origins[:, None]+np.arange(h)
    if history.min() < day or target[tr].max() >= history[te].min():
        raise ValueError("Invalid time split")
    a = x[history, -1]
    b = x[history, :-1].reshape(len(origins), -1)
    y = x[target, -1]
    wrong = x[history[te]-day, :-1].reshape(te.sum(), -1)
    val = (origins >= 360*day) & (origins+h <= 480*day)
    out, choice = [], []
    for i, (train, test) in enumerate(regression_views(a, b, tr, te, wrong)):
        if train is not None:
            if select is None:
                m = make_pipeline(StandardScaler(), Ridge(alpha=100)).fit(train, y[tr])
            else:
                vx = [a[val], b[val], np.column_stack([a[val], b[val]])][i]
                m, record = select(train, y[tr], vx, y[val])
                choice.append(record)
        err = y[te]-m.predict(test)
        out.append(((err**2).mean(1), abs(err).mean(1)))
    row = summary(origins[te], out, "origin", week=7*day//h)
    if choice:
        row.update(choice=choice, validation_origins=int(val.sum()))
    row.update(training_origins=int(tr.sum()), day=day, horizon=h)
    return row


def main():
    import torch
    from .fetch import verify
    from bench.fetch import fetch, physionet
    from bench.core import ROOT
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("group", choices=["image", "eeg", "ett", "ecg"])
    key = p.parse_args().group
    torch.set_num_threads(1)
    if key == "ecg":
        manifest = json.loads((ROOT/"manifest.json").read_text())
        for name in ["ptbsha", "ptb.csv", "scp.csv"]:
            fetch((name, manifest[name]["url"], manifest[name]["sha256"]), True)
        for entry in physionet(manifest, "ecg"):
            fetch(entry, True)
    else:
        verify()
    if key == "ett":
        rows = {db:series(db) for db in ["ETTh1", "ETTh2", "ETTm1", "ETTm2"]}
    else:
        rows = {key:dict(image=images, eeg=brain, ecg=heart)[key]()}
    WORK.mkdir(parents=True, exist_ok=True)
    res = dict(environment=environment(), rows=rows)
    (WORK/f"{key}.json").write_text(json.dumps(res, indent=2, allow_nan=False)+"\n")
    print(rows)


if __name__ == "__main__":
    main()
