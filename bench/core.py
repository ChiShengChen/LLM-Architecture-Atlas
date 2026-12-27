"""Shared accounting. Run modules as python -m bench.<name> from repository root."""
import os
import json
import platform
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent
DATA = Path(os.environ.get("ATLAS_DATA", Path.home()/".cache/atlas-v7/raw"))
WORK = Path(os.environ.get("ATLAS_WORK", DATA.parent / "work"))


def environment():
    import torch
    return dict(python=platform.python_version(), torch=str(torch.__version__),
                device="cpu", threads=torch.get_num_threads(), precision="float32",
                cpu=platform.processor() or platform.machine(), numpy=np.__version__)


def timing(call, n=20):
    """Warm cache. Include call/dispatch, exclude model loading and downloads."""
    call()
    dt = []
    for _ in range(n):
        t = time.perf_counter_ns()
        call()
        dt.append((time.perf_counter_ns() - t) / 1e6)
    return {"n": n, "ms_p50": float(np.median(dt)), "ms_p95": float(np.quantile(dt, .95))}


def save(key, obj):
    def convert(x):
        if isinstance(x, np.generic):
            return x.item()
        raise TypeError(type(x))
    out = WORK / "results"
    out.mkdir(parents=True, exist_ok=True)
    doc = dict(experiment=key, environment=environment(), results=obj)
    temp = out / (key+".tmp")
    temp.write_text(json.dumps(doc, default=convert, allow_nan=False, indent=2,
                               ensure_ascii=False)+"\n", encoding="utf-8")
    temp.replace(out / (key+".json"))


def ci(a, seed=2026, size=5000):
    a = np.asarray(a, dtype=float)
    assert a.ndim == 1 and len(a) > 1
    values = np.random.default_rng(seed).choice(a, (size, len(a))).mean(1)
    return [a.mean(), *np.quantile(values, [.025, .975])]


def checkpoint(repo):
    p = DATA / repo.replace("/", "_")
    if not (p/"model.safetensors").is_file():
        raise FileNotFoundError(f"Run python -m bench.fetch for {repo}")
    return p
