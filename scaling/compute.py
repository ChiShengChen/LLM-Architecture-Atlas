"""Refine costs around three budgets. Reuse identical input order and optimization paths."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from multiprocessing import get_context
from .protocol import WIDTHS, SEEDS, STEPS, TOKENS, CONTEXT, parameters

REF_STEPS = (128, 256, 512)


def cost(d, steps, method):
    # One multiply-add = 2 FLOPs. x3 is an approximate forward+backward factor.
    if method == "6ND":
        terms = parameters(d)
    elif method == "causal":
        terms = 24*d*d + 256*d + 2*(CONTEXT+1)*d
    else:
        raise ValueError(method)
    return 6*terms*steps*TOKENS


def target(d, ref, method):
    return round(cost(64, ref, method)/cost(d, 1, method))


def plan(d):
    exact = {target(d, ref, method) for method in ("6ND","causal") for ref in REF_STEPS}
    if max(exact)>max(STEPS):
        raise ValueError("Budget outside the original training data")
    return sorted(exact | {s for s in STEPS if s <= max(exact)})


def repeat(job):
    from .train import worker
    return worker(job, plan(job[0]))


def main():
    from bench.core import WORK, environment
    from .train import setup
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--jobs", type=int, default=1, choices=range(1, 9))
    args = arg.parse_args()
    setup()
    jobs = [(d,s) for d in WIDTHS for s in SEEDS]
    with ProcessPoolExecutor(max_workers=args.jobs, mp_context=get_context("spawn")) as pool:
        data = list(pool.map(repeat, jobs))
    hashes = [r.pop("indices") for r in data]
    if any(x!=hashes[0] for x in hashes):
        raise ValueError("Input order mismatch")
    WORK.mkdir(parents=True, exist_ok=True)
    r = dict(environment=environment(), index_sha256=hashes[0], runs=data)
    (WORK/"matched.json").write_text(json.dumps(r, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
