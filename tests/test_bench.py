"""Lightweight checks against the published, non-raw summaries."""
import json
import math
from pathlib import Path
import re
from statistics import mean
import unittest
from tempfile import TemporaryDirectory
import csv

from bench import tables
from bench.cohort import cohort

ROOT = tables.ROOT


class Bench(unittest.TestCase):
    def get(self, key):
        return tables.read(ROOT/"results", key)

    def test_download_lock(self):
        manifest = json.loads((ROOT/"manifest.json").read_text())
        self.assertEqual(len(manifest), 54)
        self.assertEqual(len({v["url"] for v in manifest.values()}), 54)
        self.assertEqual(sum(x.endswith(".safetensors") for x in manifest), 9)
        for path, row in manifest.items():
            self.assertFalse(Path(path).is_absolute())
            self.assertNotIn("..", Path(path).parts)
            self.assertRegex(row["sha256"], "^[0-9a-f]{64}$")
            self.assertTrue(row["url"].startswith("https://"))
            if "huggingface.co" in row["url"]:
                self.assertRegex(row["url"], "/resolve/[0-9a-f]{40}/")
        self.assertEqual(sum(x.endswith(".mat") for x in manifest), 18)
        self.assertEqual(sum(x.endswith("sha") for x in manifest), 2)

    def test_language_paired_windows(self):
        d = self.get("language")
        starts = d["block_starts"]
        self.assertEqual(64, len(starts))
        self.assertEqual(4096, d["tokens_scored"])
        self.assertGreaterEqual(min(b-a for a, b in zip(starts, starts[1:])), 320)
        self.assertLessEqual(starts[-1] + 320, d["token_count"])
        for m in d["models"].values():
            raw = m["mean_nll_by_block"]
            for k, v in raw.items():
                self.assertEqual(len(v), 64)
                self.assertAlmostEqual(math.exp(mean(v)), m["ppl"][k])
            self.assertAlmostEqual(m["short_minus_long"][0], mean(raw["ctx32"])-mean(raw["ctx256"]))
            self.assertAlmostEqual(m["swapped_minus_long"][0], mean(raw["swapped256"])-mean(raw["ctx256"]))

    def test_vision_counts(self):
        v = self.get("vision")
        cm = v["metrics"]["original"]["confusion"]
        for d in v["metrics"].values():
            self.assertEqual([sum(r) for r in d["confusion"]], [100]*10)
            self.assertAlmostEqual(sum(row[i] for i, row in enumerate(d["confusion"]))/1000, d["top1"])
        self.assertEqual(v["metrics"]["images_shifted_one_class"]["confusion"], cm[-1:]+cm[:-1])
        self.assertAlmostEqual(v["metrics"]["same_image"]["top1"], .1)
        self.assertEqual(sum(cm[1]), 100)
        self.assertEqual(cm[1][9], 37)

    def test_forecast_totals(self):
        f = self.get("forecast")
        self.assertEqual(len(f["rows"]), 40)
        self.assertEqual(sum(r["origins"] for r in f["rows"]), 5*1800)
        traces = {(r["dataset"], r["horizon"]): r for r in f["origin_mae"]}
        self.assertEqual(len(traces), 8)
        for r in f["rows"]:
            t = traces[r["dataset"], r["horizon"]]
            s = 24 if r["dataset"][3] == "h" else 96
            self.assertEqual(t["start"], 16*30*s)
            self.assertEqual(t["start"]+r["origins"]*r["horizon"], 20*30*s)
            errors = t["abs_errors"][r["model"]]
            self.assertEqual(len(errors), r["origins"])
            self.assertAlmostEqual(mean(errors), r["mae"], delta=5.01e-7)
            self.assertLessEqual(r["mae"], r["rmse"])
            if "coverage80" in r:
                self.assertTrue(0 <= r["coverage80"] <= 1 and r["width80"] > 0)
            else:
                self.assertFalse(r["model"].startswith("bolt"))
        self.assertEqual(tables.blocks([1]*12, 5, draws=20), (1., 1., 1.))

    def test_ecg_macro(self):
        d = self.get("ecg")
        self.assertEqual(d["split"], [240, 80, 120])
        for rep in ["descriptor", "hubert"]:
            r = d[rep]
            for key in ["auroc", "ba", "ap", "brier"]:
                self.assertAlmostEqual(mean(v[key] for k, v in r.items() if k != "macro"), r["macro"][key])
        self.assertEqual(d["valid_draws"], 2000)
        for label in ["NORM", "MI", "STTC", "CD", "HYP"]:
            self.assertEqual(d["descriptor"][label]["positives"], d["hubert"][label]["positives"])
            for size, positive in zip(d["split"], d["hubert"][label]["positives"]):
                self.assertTrue(0 < positive < size)

    def test_cohort_duplicates_and_order(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "dummy.csv"
            with p.open("w") as f:
                out = csv.writer(f)
                out.writerow(["patient_id", "ecg_id", "strat_fold"])
                for i in range(1500):
                    out.writerow([i, 2*i+1, i % 10+1])
                    out.writerow([i, 2*i, i % 10+1])
            sample = cohort(p)
            self.assertEqual(len({r["patient_id"] for r in sample}), 440)
            self.assertEqual(sample, cohort(p))
            self.assertTrue(all(int(r["ecg_id"]) % 2 == 0 for r in sample))

    def test_regenerate_tables(self):
        self.assertEqual(tables.tables(ROOT/"results"), (ROOT/"tables.md").read_text(encoding="utf8"))
        for file in ROOT.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if not link.startswith("https:"):
                    self.assertTrue((ROOT/link.split("#")[0]).exists(), link)


if __name__ == "__main__":
    unittest.main()
