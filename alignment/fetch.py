"""Verify V8's new training split and reuse all pinned V5/V6 inputs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from bench.core import ROOT
from bench.fetch import fetch


def files():
    manifest = json.loads((ROOT/"manifest.json").read_text())
    yield ("cifar-train.parquet", manifest["images.parquet"]["url"].replace("test-", "train-"),
           "8428b53a88a11ac374111006708df51469e315a22ac6d66470afd9c78d2ae883")
    for name, r in manifest.items():
        if name.startswith(("bnci/", "ETT")) or r["group"] == "vision":
            yield name, r["url"], r["sha256"]


def verify(download=False):
    with ThreadPoolExecutor(4) as pool:
        totals = list(pool.map(lambda t: fetch(t, verify=not download), files()))
    print(f"{len(totals)} verified files, {sum(totals):,} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    verify(parser.parse_args().fetch)
