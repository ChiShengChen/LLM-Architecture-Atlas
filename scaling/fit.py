"""Two-dimensional held-out extrapolation, implemented with the Python standard library."""
import math
import json
from pathlib import Path
from statistics import mean, stdev
from .protocol import WIDTHS, STEPS, SIZES, P_STEPS, SEEDS, TOKENS, parameters

ROOT = Path(__file__).parent


def read(key):
    return json.loads((ROOT/(key+".json")).read_text())


def gradient(xs, ys):
    mx, my = mean(xs), mean(ys)
    return math.fsum((x-mx)*(y-my) for x,y in zip(xs,ys,strict=True))/math.fsum((x-mx)**2 for x in xs)


def fit(sizes, budgets, grid):
    """OLS on a rectangular grid, log L ~ c - a log N - b log D."""
    xx, yy = [math.log(n) for n in sizes], [math.log(d) for d in budgets]
    z = [[math.log(grid[n,d]) for d in budgets] for n in sizes]
    a = -gradient(xx, [mean(row) for row in z])
    b = -gradient(yy, [mean(col) for col in zip(*z)])
    c = mean(map(mean, z)) + a*mean(xx)+b*mean(yy)
    return dict(c=c, alpha=a, beta=b)


def predict(fitted, n, d):
    return math.exp(fitted["c"]-fitted["alpha"]*math.log(n)-fitted["beta"]*math.log(d))


def assess(sizes, budgets, grid):
    """Exclude the union of the largest size and last step, including the corner."""
    sizes, budgets = sorted(sizes), sorted(budgets)
    if len(sizes)<3 or len(budgets)<3 or set(grid)!={(n,d) for n in sizes for d in budgets}:
        raise ValueError("Incomplete scaling grid")
    if any(not math.isfinite(x) or x<=0 for x in [*sizes,*budgets,*grid.values()]):
        raise ValueError("Invalid domain")
    fit_grid = fit(sizes[:-1], budgets[:-1], grid)
    rows = []
    for n in sizes:
        for d in budgets:
            nx, dx = min(n, sizes[-2]), min(d, budgets[-2])
            actual = grid[n,d]
            role = {(False,False):"fit",(True,False):"width",(False,True):"duration",
                    (True,True):"both"}[n!=nx, d!=dx]
            guess = predict(fit_grid, n, d)
            rows.append(dict(n=n,d=d,role=role,actual=actual,prediction=guess,carry=grid[nx,dx],
                             error=guess-actual))
    held = [x for x in rows if x["role"] != "fit"]
    metrics = {}
    for subset in ("width", "duration", "both", "all"):
        sel = [x for x in held if x["role"]==subset or subset=="all"]
        metrics[subset] = dict(count=len(sel), **{key:mean(abs(x[key]-x["actual"]) for x in sel)
                                              for key in ["prediction", "carry"]})
    return dict(fit=fit_grid, metrics=metrics, points=rows)


def size(label):
    return round(float(label[:-1]) * {"b":1e9, "m":1e6}[label[-1]])


def author(res):
    entries = {(size(r["size"]), r["step"]):math.log(r["ppl"]) for r in res["rows"]}
    if len(entries)!=len(res["rows"]):
        raise ValueError("Duplicate official evaluation")
    return assess([size(x) for x in SIZES], P_STEPS, entries)


def byte(res):
    f = {(r["width"], r["seed"]):r for r in res["runs"]}
    if len(f) != len(res["runs"]) or set(f) != {(d,s) for d in WIDTHS for s in SEEDS}:
        raise ValueError("Unexpected training matrix")
    for (width, _), r in f.items():
        if (r["parameters"]!=parameters(width) or [x["step"] for x in r["curve"]] != list(STEPS)
            or any(p['targets']!=p['step']*TOKENS or ('test_nll' in p)!=(p['step']==STEPS[-1])
                   for p in r['curve'])):
            raise ValueError("Wrong architecture, budget, or test exposure")
    def run(seeds):
        grid = {(parameters(d),t*TOKENS):mean(f[d,s]["curve"][j]["validation_nll"] for s in seeds)
                    for d in WIDTHS for j,t in enumerate(STEPS)}
        return assess([parameters(d) for d in WIDTHS], [t*TOKENS for t in STEPS], grid)
    report = run(SEEDS)
    report['fits_per_seed'] = {str(s):run([s])["fit"] for s in SEEDS}
    tests = []
    for d in WIDTHS:
        scores = [f[d,s]["curve"][-1]["test_nll"] for s in SEEDS]
        tests.append(dict(width=d, n=parameters(d), mean=mean(scores), sd=stdev(scores),
                          bits_per_byte=mean(scores)/math.log(2)))
    report['test'] = tests
    return report


def matched(base, repeat):
    from .compute import cost, target, plan, REF_STEPS
    if base["index_sha256"] != repeat["index_sha256"]:
        raise ValueError("Training blocks differ")
    initial = {(r["width"], r["seed"], v["step"]):v["validation_nll"]
               for r in base["runs"] for v in r["curve"]}
    seen = {}
    for r in repeat["runs"]:
        d, seed = r["width"], r["seed"]
        if ([p["step"] for p in r["curve"]] != plan(d) or r["parameters"]!=parameters(d)
            or seed not in SEEDS or d not in WIDTHS):
            raise ValueError("Refinement grid mismatch")
        for v in r["curve"]:
            key = (d,seed,v["step"])
            if key in seen or v['targets']!=v['step']*TOKENS or "test_nll" in v:
                raise ValueError("Invalid repeated measurement")
            seen[key] = v["validation_nll"]
    overlap = set(initial) & set(seen)
    if any(initial[k]!=seen[k] for k in overlap) or len(repeat["runs"])!=len(SEEDS)*len(WIDTHS):
        raise ValueError("Training trajectories changed")
    rows = []
    for method in ("6ND","causal"):
        for ref in REF_STEPS:
            budget = cost(64, ref, method)
            for width in WIDTHS:
                step = target(width, ref, method)
                values = [seen[width, seed, step] for seed in SEEDS]
                actual = cost(width, step, method)
                rows.append(dict(method=method, budget=budget, width=width, step=step,
                                 estimate=actual, mismatch=abs(actual/budget-1),
                                 mean=mean(values), sd=stdev(values)))
    return dict(overlap=len(overlap), rows=rows, max_gap=max(x["mismatch"] for x in rows))


def report():
    base, external = read("byte"), read("pythia")
    trials = {}
    for start in (3000,13000):
        sub = {(size(r["size"]), r["step"]):math.log(r["ppl"]) for r in external["rows"] if r["step"]>=start}
        check = assess([size(x) for x in SIZES],[s for s in P_STEPS if s>=start],sub)
        trials[str(start)] = {k:check[k] for k in ("fit","metrics")}
    return dict(byte=byte(base),pythia=author(external),late=trials,compute=matched(base,read("matched")))


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, allow_nan=False))
