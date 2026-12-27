"""Measurement grid. The largest size and longest schedule are extrapolation tests."""
WIDTHS = (32, 48, 64, 96, 128)
SEEDS = (124, 237, 350, 463)
STEPS = (64, 128, 256, 512, 1024, 2048)
CONTEXT, BATCH, EVAL_BLOCKS = 64, 16, 1024
TOKENS = CONTEXT * BATCH
SIZES = ("70m", "160m", "410m", "1.4b", "2.8b", "6.9b", "12b")
P_STEPS = (1000, 3000, 13000, 33000, 73000, 143000)


def parameters(d):
    # Embeddings, position, two residual blocks (bias-free projections + two LNs), final LN.
    return (256+CONTEXT)*d + 2*(12*d*d+4*d) + 2*d


def inputs():
    import json
    from pathlib import Path
    return json.loads(Path(__file__).with_name("inputs.json").read_text())


def verify(download=False):
    from concurrent.futures import ThreadPoolExecutor
    from bench.fetch import fetch
    with ThreadPoolExecutor(4) as pool:
        jobs = [(file, r["url"], r["sha256"]) for file, r in inputs().items()]
        sizes = list(pool.map(lambda j: fetch(j, verify=not download), jobs))
        print(f"{len(sizes)} verified files, {sum(sizes):,} bytes")


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fetch", action="store_true")
    verify(p.parse_args().fetch)
