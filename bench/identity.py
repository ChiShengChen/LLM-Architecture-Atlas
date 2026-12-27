"""Negative control using real EEG features and deliberately artificial labels."""
import numpy as np
from sklearn.preprocessing import StandardScaler
from scipy.spatial.distance import cdist
from .core import save
from .eeg import load


def nearest(x, people, train, test):
    assert not np.any(train & test)
    scale = StandardScaler().fit(x[train])
    distances = cdist(scale.transform(x[test]), scale.transform(x[train]), metric="sqeuclidean")
    return people[train][np.argmin(distances, axis=1)]


def check(x, people, run, assignments, rotation):
    """Use the same test set and 30 training trials per source subject in both arms."""
    persons = np.unique(people)
    assert len(persons) == 32 and np.all(persons == np.arange(1, 33))
    group_a = np.isin(people, rotation[:16])
    test = group_a & (run == 2)
    dest = people[test] - 1
    out = {}
    for mode, group in [("shared", group_a), ("disjoint", ~group_a)]:
        train = group & (run < 2)
        assert train.sum() == 480 and test.sum() == 240
        neighbor = nearest(x, people, train, test) - 1
        overlap = np.intersect1d(people[train], people[test])
        accuracy = (assignments[:, neighbor] == assignments[:, dest]).mean(1)
        out[mode] = dict(train_people=len(np.unique(people[train])), overlap=len(overlap),
                         identity_match=(neighbor == dest).mean(), pseudo_accuracy=accuracy)
    return out


def main():
    x, _, people, run = load("physio", "spd")
    rng = np.random.default_rng(2026)
    # Independent fair coins, constant for the same person across all runs.
    assignments = rng.integers(0, 2, size=(1000, 32))
    rotation = rng.permutation(np.unique(people))
    pairs = [check(x, people, run, assignments, order) for order in (rotation, rotation[::-1])]
    result = {}
    for name in ["shared", "disjoint"]:
        score = np.mean([v[name]["pseudo_accuracy"] for v in pairs], axis=0)
        match = np.mean([v[name]["identity_match"] for v in pairs])
        result[name] = dict(shared_people_per_fold=pairs[0][name]["overlap"],
                            identity_match=match, expected=.5+.5*match, mean=score.mean(),
                            randomization_quantiles=np.quantile(score, [.025, .975]).tolist())
    save("identity", dict(labels="iid binary pseudo-label per person", seed=2026, draws=1000,
                          folds=2, train_per_fold=480, test_per_fold=240, cases=result))
    print(result)


if __name__ == "__main__":
    main()
