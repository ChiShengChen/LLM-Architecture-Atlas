"""Frozen ECG descriptors under lead and time perturbations. Test-only interventions."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from scipy.stats import rankdata
from .ecg import descriptor, load_data, LABELS
from .core import save


def intervene(x):
    """Do not train on perturbed examples or change the targets."""
    zero = x.copy()
    zero[:, 6:] = 0
    swapped = x.copy()
    swapped[:, [0, 1]] = x[:, [1, 0]]
    yield "reference", x
    yield "reverse_time", x[:, :, ::-1]
    yield "swap_I_II", swapped
    yield "silence_V1_V6", zero
    yield "gain_twice", x*2


def main():
    x, y, folds = load_data()
    tr, te = folds <= 8, folds == 10
    train = descriptor(x[tr])
    models = [make_pipeline(StandardScaler(), LogisticRegression(C=.1, max_iter=1000)).fit(train, t)
              for t in y[tr].T]
    target = y[te]
    index = np.random.default_rng(2026).integers(len(target), size=(2000, len(target)))
    truth = target[index]
    n = truth.sum(axis=1)
    ok = ((n > 0) & (n < len(target))).all(axis=1)
    n = n[ok]
    results = {}
    for name, test in intervene(x[te]):
        features = descriptor(test)
        pred = np.column_stack([m.predict_proba(features)[:, 1] for m in models])
        auc = roc_auc_score(target, pred, average=None)
        ap = average_precision_score(target, pred, average=None)
        ranks = rankdata(pred[index[ok]], axis=1)
        samples = (((truth[ok]*ranks).sum(1)-n*(n+1)/2)/(n*(len(target)-n))).mean(1)
        if name == "reference":
            base, baseline_auc, scores = pred, auc, samples
        results[name] = dict(auroc=auc.mean(), ap=ap.mean(), per_label=dict(zip(LABELS, auc)),
                             max_probability_shift=np.max(np.abs(pred-base)),
                             mean_probability_shift=np.mean(np.abs(pred-base)),
                             delta_auc=[np.mean(auc-baseline_auc), *np.quantile(samples-scores, [.025, .975])])
    save("stress", dict(test_patients=len(target), valid_draws=ok.sum(), cases=results))
    for key, row in results.items():
        print(key, round(float(row["auroc"]), 6), [round(float(v), 6) for v in row["delta_auc"]])


if __name__ == "__main__":
    main()
