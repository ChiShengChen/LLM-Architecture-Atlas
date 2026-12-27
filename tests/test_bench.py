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
        self.assertEqual(len(manifest), 55)
        self.assertEqual(len({v["url"] for v in manifest.values()}), 55)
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

    def test_eeg_subject_aggregation(self):
        from bench.eeg_tables import render, figure
        import xml.etree.ElementTree as ET
        d = self.get("eeg")
        net = self.get("eegnet")
        self.assertEqual(d["seeds"], [2026, 2027, 2028])
        for db, n in [("bnci", 9), ("physio", 32)]:
            self.assertEqual(len(d[db]), 8)
            within = net[db]["within"]
            self.assertEqual(len(within["by_subject"]), n)
            self.assertAlmostEqual(mean(within["by_subject"]), within["ba_ci"][0])
            for k, row in d[db].items():
                self.assertTrue({"zero", "within", "from_other"}.issubset(row))
                for name, scores in row.items():
                    v = scores["by_subject"]
                    self.assertEqual(len(v), n)
                    self.assertTrue(all(0 <= a <= 1 for a in v))
                    self.assertAlmostEqual(mean(v), scores["ba_ci"][0])
                    self.assertAlmostEqual(mean(v) - mean(d[db]["spd"][name]["by_subject"]),
                                           scores["vs_spd"][0])
                    if name in ["zero", "within"]:
                        m = scores["mean_metrics"]
                        self.assertTrue(-1 <= m["kappa"] <= 1 and 0 <= m["macro_f1"] <= 1)
                        if db == "bnci":
                            self.assertAlmostEqual(m["accuracy"], mean(v))
                if k in ("power", "spd", "ttm", "eegpt", "cbramod"):
                    self.assertEqual({v for v in row if v.startswith("k")},
                                     {"k1", "k4", "k8", "k16", "k32" if db == "bnci" else "k30"})
        self.assertEqual(render(d, net), (ROOT/"eeg_tables.md").read_text(encoding="utf8"))
        svg = (ROOT/"calibration.svg").read_text(encoding="utf8")
        self.assertEqual(figure(d), svg)
        self.assertEqual(len(ET.fromstring(svg).findall(".//{*}circle")), 60)

    def test_stress_and_identity(self):
        stress = self.get("stress")
        a = stress["cases"]
        baseline = self.get("ecg")["descriptor"]["macro"]["auroc"]
        self.assertEqual(stress["test_patients"], 120)
        for k, scores in a.items():
            self.assertAlmostEqual(scores["auroc"]-baseline, scores["delta_auc"][0])
        self.assertAlmostEqual(a["gain_twice"]["auroc"], baseline)
        self.assertGreater(a["gain_twice"]["mean_probability_shift"], .1)
        self.assertLess(a["reverse_time"]["max_probability_shift"], 1e-5)
        d = self.get("identity")
        self.assertIn("pseudo", d["labels"])
        self.assertEqual(d["folds"]*d["test_per_fold"], 480)
        for arm, row in d["cases"].items():
            self.assertEqual(row["shared_people_per_fold"], 16 if arm=="shared" else 0)
            self.assertAlmostEqual(.5+.5*row["identity_match"], row["expected"])
            self.assertLess(abs(row["mean"] - row["expected"]), .02)

    def test_choice(self):
        choice = self.get("choice")
        self.assertEqual(choice["n"], 280)
        self.assertEqual(sum(choice["choices"].values()), 280)
        self.assertAlmostEqual(sum(n/int(k) for k,n in choice["choices"].items())/280, choice["uniform"])
        for v in choice["models"].values():
            self.assertEqual(sum(v["letter_counts"]), 280)
            self.assertEqual(len(v["hits_by_subject"]), 14)
            self.assertAlmostEqual(sum(v["hits_by_subject"].values()), 280*v["accuracy"])
            self.assertAlmostEqual(v["original_minus_rotated"][0], v["accuracy"] - v["rotated_accuracy"])
            self.assertLessEqual(v["same_content"] + v["same_letter"], 1)

    def test_interactive_measurements(self):
        from practice import build
        html = (build.HERE/"Atlas-Lab.html").read_text()
        ids = re.findall(r'\bid="([\w-]+)"', html.split("<script>")[0])
        self.assertEqual(len(set(ids)), len(ids))
        self.assertNotIn("@@TASKS@@", html)
        tasks = build.comparisons()
        self.assertEqual(len(tasks), 6)
        for task in tasks:
            self.assertTrue((build.ROOT/task["url"].removeprefix(build.ORIGIN)).exists())
            for scores in task["values"].values():
                self.assertEqual(len(scores), len(task["labels"]))
                self.assertTrue(all(v is None or math.isfinite(v) for v in scores))
        self.assertAlmostEqual(tasks[0]["values"]["EEGPT"][0], self.get("eeg")["bnci"]["eegpt"]["zero"]["ba_ci"][0])
        self.assertIsNone(tasks[0]["values"]["EEGNet 小型版"][0])

    def test_cache_matches_tensor_bytes(self):
        d = self.get("serving")
        self.assertEqual(len(d["rows"]), 4)
        for r in d["rows"]:
            dim = 128 if r["model"] == "14m" else 256
            self.assertEqual(r["cache_bytes"], 2*6*dim*4*(r["input_tokens"]+r["outputs"]-1))
            self.assertEqual(r["cache_bytes"], r["cache_formula_bytes"])
            self.assertEqual(r["weights_bytes"], self.get("language")["models"][r["model"]]["params"]*4)
            self.assertTrue(0 < r["ttft_ms"]["p50"] <= r["ttft_ms"]["p95"])

    def test_regenerate_tables(self):
        self.assertEqual(tables.tables(ROOT/"results"), (ROOT/"tables.md").read_text(encoding="utf8"))
        for file in ROOT.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if not link.startswith("https:"):
                    self.assertTrue((ROOT/link.split("#")[0]).exists(), link)


if __name__ == "__main__":
    unittest.main()
