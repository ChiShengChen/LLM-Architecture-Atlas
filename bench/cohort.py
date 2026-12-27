"""Deterministic PTB-XL subsample. No labels or demographics used for sampling."""
import csv
from random import Random


def cohort(path):
    with path.open(encoding="utf8") as f:
        rows = sorted(csv.DictReader(f), key=lambda r: int(r["ecg_id"]))
    seen = set()
    buckets = [[], [], []]
    for r in rows:
        if r["patient_id"] in seen:
            continue
        seen.add(r["patient_id"])
        k = int(r["strat_fold"])
        assert 1 <= k <= 10
        buckets[max(0,k-8)].append(r)
    for i, n in enumerate([240,80,120]):
        Random(2026+i).shuffle(buckets[i])
        buckets[i] = buckets[i][:n]
        assert len(buckets[i]) == n
    return sum(buckets, [])
