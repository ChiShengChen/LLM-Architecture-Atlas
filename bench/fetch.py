"""Download only requested groups. No user data, tokens or remote code are needed."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
import json
from pathlib import Path
import shutil
from tempfile import NamedTemporaryFile
import time
from urllib.request import urlopen

from .cohort import cohort
from .core import DATA, ROOT


def digest(p):
    with p.open("rb") as handle:
        return file_digest(handle, "sha256").hexdigest()


def fetch(item, verify):
    name, url, expected = item
    path = DATA / name
    if not url.startswith("https://") or not path.resolve().is_relative_to(DATA.resolve()):
        raise ValueError(name)
    if path.is_file():
        if digest(path) != expected:
            raise ValueError(f"Existing file differs from the pinned copy: {path}")
        return path.stat().st_size
    if verify:
        raise FileNotFoundError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(3):
        try:
            with NamedTemporaryFile(delete=False, dir=path.parent) as tmp:
                temp = Path(tmp.name)
            try:
                with urlopen(url, timeout=120) as src, temp.open("wb") as output:
                    shutil.copyfileobj(src, output)
                if digest(temp) != expected:
                    raise ValueError(f"Unexpected checksum: {name}")
                temp.replace(path)
                return path.stat().st_size
            finally:
                temp.unlink(missing_ok=True)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2**attempt)


def physionet(entries, group):
    # Verify the official checksum list before using its entries.
    index = "eegsha" if group == "eeg" else "ptbsha"
    hashes = {row.split()[-1].removeprefix("./"): row.split()[0]
              for row in (DATA/index).read_text().splitlines() if row.strip()}
    base = entries[index]["url"].rsplit("/", 1)[0] + "/"
    if group == "eeg":
        files = [f"S{s:03d}/S{s:03d}R{r:02d}.edf" for s in range(1, 33) for r in [4, 8, 12]]
    else:
        for f in ["ptb.csv", "scp.csv"]:
            assert entries[f]["sha256"] == hashes[entries[f]["url"].split("/")[-1]]
        files = [row["filename_lr"]+ext for row in cohort(DATA/"ptb.csv") for ext in (".hea", ".dat")]
    return [(group+"/"+name, base+name, hashes[name]) for name in files]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("groups", nargs="+", choices=["language", "vision", "forecast", "ecg", "eeg", "all"])
    p.add_argument("--verify", action="store_true", help="Do not contact the network")
    p.add_argument("--workers", type=int, choices=range(1, 9), default=3)
    args = p.parse_args()
    entries = json.loads((ROOT/"manifest.json").read_text())
    groups = {v["group"] for v in entries.values()} if "all" in args.groups else set(args.groups)
    with ThreadPoolExecutor(args.workers) as pool:
        for g in sorted(groups):
            files = [(k, v["url"], v["sha256"]) for k, v in entries.items() if v["group"] == g]
            sizes = list(pool.map(lambda item: fetch(item, args.verify), files))
            if g in ("ecg", "eeg"):
                extra = physionet(entries, g)
                sizes.extend(pool.map(lambda item: fetch(item, args.verify), extra))
            print(f"{g}: {len(sizes)} verified files, {sum(sizes):,} bytes", flush=True)


if __name__ == "__main__":
    main()
