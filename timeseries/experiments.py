"""Synthetic controls for review.md. No model weights, patient records or fitting to real data."""
import json
from math import sin
from random import Random
from statistics import mean

if __package__:
    from . import demo
else:
    import demo


def forecast(seed=19):
    # In the second case, a centered smoother was prepared *before* the split.
    rng = Random(seed)
    series = [2*sin(t/9)+rng.gauss(0, 1) for t in range(500)]
    origins = range(300, 499)
    def mae(offset):
        return mean(abs(series[t+1]-mean(series[t-2+offset:t+1+offset])) for t in origins)
    return dict(origins=len(origins), trailing_mae=mae(0), leaked_centered_mae=mae(1))


def identity(seed=41):
    # Only a stable subject signature and jitter, no generalizable class information.
    # One random label per person. The second protocol reserves the odd-numbered IDs.
    rng = Random(seed)
    rows = [(i, w, i+rng.uniform(-.04, .04)) for i in range(80) for w in range(8)]
    labels = [rng.randrange(2) for _ in range(80)]
    def evaluate(test):
        train = [r for r in rows if not test(r)]
        held = [r for r in rows if test(r)]
        overlap = {i for i, _, _ in train} & {i for i, _, _ in held}
        hits = []
        for i, _, x in held:
            j, _, _ = min(train, key=lambda r: abs(r[2]-x))
            hits.append(labels[i] == labels[j])
        return dict(shared_subjects=len(overlap), test_windows=len(held), accuracy=mean(hits))
    return dict(windows=evaluate(lambda row: row[1] >= 4), subjects=evaluate(lambda row: row[0] % 2 == 1))


def montage():
    vals = demo.brainomni2()
    return {k: abs(v-vals["original"]) for k, v in vals.items() if k != "original"}


def morphology():
    # Match every interval with both labels. Width is defined by construction.
    rows = []
    for rr in range(700, 901, 10):
        for label, w in enumerate((25, 52)):
            x = demo.pulse_train(w, centers=(1200-rr, 1200, 1200+rr))
            fwhm = sum(z >= .5 for z in x[900:1500])
            rows.append((rr, fwhm, label))
    return dict(pairs=len(rows)//2, rr_threshold_accuracy=mean((rr > 800) == y for rr, _, y in rows),
                width_threshold_accuracy=mean((width > 60) == y for _, width, y in rows))


def results():
    return demo.rounded({f.__name__: f() for f in (forecast, identity, montage, morphology)})


if __name__ == "__main__":
    print(json.dumps(results(), indent=2, allow_nan=False))
