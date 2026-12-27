"""Exact finite examples. Python standard library only. No data or fitting required."""
from collections import defaultdict
from itertools import product
import math
import json


def risks(events, columns):
    """Exact Bayes log loss (nats) and squared risk of the conditional mean."""
    groups = defaultdict(list)
    for row in events:
        groups[tuple(row[i] for i in columns)].append(row[2])
    entropy = brier = 0.
    for ys in groups.values():
        p = sum(ys)/len(ys)
        entropy -= sum(math.log(p if y else 1-p) for y in ys)
        brier += sum((y-p)**2 for y in ys)
    return entropy/len(events), brier/len(events)


def examples():
    pairs = list(product((0, 1), repeat=2))
    out = {}
    for name, events in {
        "redundant": [(a,a,a) for a,b in pairs],
        "complement": [(a,b,a^b) for a,b in pairs],
        "irrelevant": [(a,b,a) for a,b in pairs],
    }.items():
        loss = [risks(events, columns) for columns in ([], [0], [1], [0,1])]
        out[name] = {"log_nats": [x for x,_ in loss], "squared": [x for _,x in loss],
                     "conditional_information": loss[1][0]-loss[3][0]}
    # A already determines the answer. B is an uninformative fair bit.
    # A correct predictor p=.9 or .1 mixes in the second bit with equal weight.
    scores = [(.9 if a else .1, .9 if b else .1, a) for a,b in pairs]
    base = sum((p-y)**2 for p,q,y in scores)/4
    joint = sum(((p+q)/2-y)**2 for p,q,y in scores)/4
    out["fixed_blend"] = dict(a=base, joint=joint, gain=base-joint)
    return out


if __name__ == "__main__":
    print(json.dumps(examples(), indent=2))
