"""Post hoc robustness check. Select the penalty on validation only, without refitting."""
import json
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from bench.core import WORK, environment
from .fetch import verify
from .study import series

GRID = (1, 10, 100, 1000, 10000)


def tuned(train, target, val, validation_y):
    candidates = []
    for alpha in GRID:
        pipe = make_pipeline(StandardScaler(), Ridge(alpha=alpha)).fit(train, target)
        mse = float(np.mean((pipe.predict(val)-validation_y)**2))
        candidates.append((mse, alpha, pipe))
    _, alpha, model = min(candidates)
    return model, {"alpha":alpha, "validation_mse":[r[0] for r in candidates]}


if __name__ == "__main__":
    import torch
    torch.set_num_threads(1)
    verify()
    res = {db:series(db, select=tuned) for db in ["ETTh1", "ETTh2", "ETTm1", "ETTm2"]}
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK/"sensitivity.json").write_text(json.dumps(dict(environment=environment(), grid=GRID,
                                         rows=res), allow_nan=False, indent=2)+"\n")
    for db, r in res.items():
        print(db, [d['alpha'] for d in r['choice']], r['a_minus_joint'])
