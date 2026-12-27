"""Paired motor-imagery probes. Fit preprocessing on the source training rows only."""
from collections import defaultdict

import numpy as np
from scipy.linalg import eigh
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from .core import WORK, ci, save

PEOPLE = {"bnci": 9, "physio": 32}
SEEDS = [2026, 2027, 2028]
KEYS = ["power", "spd", "csp_lda", "mdm", "tangent", "cbramod", "ttm", "eegpt"]


def load(db, key):
    kind = "bands" if key in ("power", "spd", "csp_lda", "mdm", "tangent") else key
    key = "cov" if key in ("csp_lda", "tangent") else "spd" if key == "mdm" else key
    rows = []
    for s in range(1, PEOPLE[db]+1):
        p = WORK / "mi_v1" / kind / f"{db}{s:02d}.npz"
        with np.load(p, allow_pickle=False) as t:
            assert (t["person"] == s).all()
            rows.append(tuple(t[n] for n in [key, "y", "person", "run"]))
    x, y, person, run = [np.concatenate(v) for v in zip(*rows)]
    assert np.isfinite(x).all() and len(y) == (5184 if db == "bnci" else 1440)
    return x, y, person, run


def split(person, run, held):
    earlier = run != run.max()
    source = earlier & (person != held)
    support = earlier & (person == held)
    test = ~earlier & (person == held)
    assert not ((source & support) | (support & test) | (source & test)).any()
    return source, support, test


def ba(y, pred):
    """One vote per class within a person, one vote per person outside."""
    return np.mean([(pred[y == c] == c).mean() for c in np.unique(y)])


def csp(train, y, query):
    """Two filter banks, one-vs-rest CSP and a shrinkage LDA."""
    def project(a, b):
        a = a / a.trace(axis1=1, axis2=2)[:, None, None]
        b = b / b.trace(axis1=1, axis2=2)[:, None, None]
        groups = np.unique(y)
        filters = []
        for label in groups if len(groups) > 2 else groups[:1]:
            pos = a[y == label].mean(0)
            neg = a[y != label].mean(0)
            _, v = eigh(pos, pos+neg)
            filters.append(v[:, [0, 1, -2, -1]])
        w = np.hstack(filters)
        return [np.log(np.einsum("ij,nik,kj->nj", w, data, w, optimize=True)) for data in (a, b)]
    features = [project(a.astype(float), b.astype(float)) for a, b in
                zip(train.swapaxes(0, 1), query.swapaxes(0, 1))]
    tx, qx = [np.hstack(v) for v in zip(*features)]
    return LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(tx, y).predict(qx)


def probe(train, y, query):
    """Fix feature scale and penalty across encoders. No tuning on held subjects."""
    norm = StandardScaler().fit(train)
    x = norm.transform(train) / np.sqrt(train.shape[1])
    q = norm.transform(query) / np.sqrt(train.shape[1])
    one_hot = np.eye(y.max()+1)[y]
    assert len(np.unique(y)) == one_hot.shape[1]
    reg = Ridge(alpha=1., solver="lsqr", max_iter=40, tol=1e-4)
    return reg.fit(x, one_hot).predict(q), q


def tangent(train, query):
    """Logarithmic coordinates after whitening by the source arithmetic mean."""
    values, vectors = np.linalg.eigh(train.astype(float).mean(0))
    invsqrt = (vectors / np.sqrt(values)[:, None, :]) @ vectors.swapaxes(-2, -1)
    i, j = np.triu_indices(train.shape[-1])

    def transform(x):
        vals, vecs = np.linalg.eigh(invsqrt @ x @ invsqrt)
        if vals.min() <= 0:
            raise ArithmeticError("Non-SPD covariance")
        z = (vecs * np.log(vals)[..., None, :]) @ vecs.swapaxes(-1, -2)
        return (z[..., i, j] * np.where(i == j, 1, np.sqrt(2))).reshape(len(x), -1)
    return transform(train), transform(query)


def decode(key, a, y, b):
    if key == "csp_lda":
        return csp(a, y, b)
    if key == "mdm":
        # Euclidean distance in Frobenius-preserving log coordinates = log-Euclidean distance.
        centers = np.array([a[y == k].mean(0) for k in np.unique(y)])
        return ((b[:, None, :] - centers)**2).sum(-1).argmin(1)
    if key == "tangent":
        a, b = tangent(a, b)
    return probe(a, y, b)[0].argmax(1)


def metrics(y, pred):
    c = y.max()+1
    cm = np.bincount(c*y + pred, minlength=c*c).reshape(c, c)
    true, guessed = cm.sum(1), cm.sum(0)
    acc = cm.trace() / cm.sum()
    chance = (true @ guessed) / cm.sum()**2
    return dict(accuracy=acc, kappa=(acc-chance)/(1-chance),
                macro_f1=np.mean(2*cm.diagonal()/(true+guessed)))


def correct(support, test, residual):
    return test @ support.T @ np.linalg.solve(support @ support.T + np.eye(len(support)), residual)


def evaluate(db, key, data):
    x, y, p, run = data
    result = defaultdict(list)
    for s in np.unique(p):
        source, support, test = split(p, run, s)
        assert (support.sum(), test.sum()) == ((288, 288) if db == "bnci" else (30, 15))
        target = y[test]
        assert len(np.unique(target)) == y.max()+1
        def record(label, predictions):
            result[label].append(ba(target, predictions))
            for k, v in metrics(target, predictions).items():
                result[label+"_"+k].append(v)
        record("within", decode(key, x[support], y[support], x[test]))
        if key in ("csp_lda", "mdm", "tangent"):
            record("zero", decode(key, x[source], y[source], x[test]))
            continue
        sc, z = probe(x[source], y[source], np.concatenate([x[support], x[test]]))
        n = int(support.sum())
        prior = sc[n:]
        residual = np.eye(y.max()+1)[y[support]] - sc[:n]
        record("zero", prior.argmax(1))
        orders = [np.random.default_rng(seed*100+s).permutation(n) for seed in SEEDS]
        for k in [1, 4, 8, 16, min(32, n)]:
            vals = []
            for order in orders:
                idx = order[:k]
                out = prior + correct(z[idx], z[n:], residual[idx])
                vals.append(ba(target, out.argmax(1)))
            result[f"k{k}"].append(np.mean(vals))
    return result


def transfer(key, a, b):
    # Both datasets encode left as 0 and right as 1. Keep only these classes.
    x, y, _, r = a
    q, labels, people, runs = b
    train = (r != r.max()) & (y < 2)
    test = (runs == runs.max()) & (labels < 2)
    tx, ty, qx = x[train], y[train], q[test]
    pred = decode(key, tx, ty, qx)
    by_person = people[test]
    return [ba(labels[test][by_person == i], pred[by_person == i]) for i in np.unique(by_person)]


def report(scores):
    refs = scores["spd"]
    out = {}
    for method, cases in scores.items():
        out[method] = {}
        for name, v in cases.items():
            if name.startswith(("zero_", "within_")):
                continue
            out[method][name] = dict(ba_ci=ci(v), by_subject=v,
                                     vs_spd=ci(np.subtract(v, refs[name])))
            if name in ("zero", "within"):
                out[method][name]["mean_metrics"] = {
                    k: np.mean(cases[name+"_"+k]) for k in ("accuracy", "kappa", "macro_f1")}
    return out


def run(keys):
    results = {db: {} for db in PEOPLE}
    identities = {}
    for key in keys:
        data = {db: load(db, key) for db in PEOPLE}
        for db, other in [("bnci", "physio"), ("physio", "bnci")]:
            meta = data[db][1:]
            assert all(np.array_equal(a, b) for a, b in zip(identities.setdefault(db, meta), meta))
            # Resume long CPU runs. Use a fresh work folder for any change of inputs or code.
            import json
            folder = WORK / "mi_v1" / "probes"
            folder.mkdir(exist_ok=True, parents=True)
            cache = folder / f"{db}_{key}.json"
            if cache.exists():
                rows = json.loads(cache.read_text())
            else:
                rows = evaluate(db, key, data[db])
                rows["from_other"] = transfer(key, data[other], data[db])
                tmp = cache.with_suffix(".tmp")
                tmp.write_text(json.dumps(rows, allow_nan=False, default=float))
                tmp.replace(cache)
            results[db][key] = rows
            print(db, key, {k: round(float(np.mean(v)), 4) for k, v in rows.items() if k in ("within","zero","from_other")}, flush=True)
    return dict(seeds=SEEDS, participants=PEOPLE, **{db: report(v) for db, v in results.items()})


if __name__ == "__main__":
    with threadpool_limits(limits=1, user_api="blas"):
        save("eeg", run(KEYS))
