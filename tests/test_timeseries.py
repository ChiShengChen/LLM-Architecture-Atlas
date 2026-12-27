"""Reproducibility, independent structural invariants, and integration links."""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

from timeseries import build, demo, experiments

ROOT = build.ROOT
VIDEO = ROOT / "video/Time-Series-FM-zh-TW.mp4"


class TimeSeriesAtlas(unittest.TestCase):
    def test_inventory(self):
        rows = demo.cases()
        self.assertEqual(Counter(r["group"] for r in rows),
                         dict(features=4, forecast=11, multi=12, eeg=12, ecg=12, bio=5))
        ids = list(demo.PROBES)
        self.assertEqual([r["id"] for r in rows], ids)
        for folder, ext in (("models", "md"), ("diagrams", "svg")):
            self.assertEqual({p.stem for p in (ROOT/folder).glob("*."+ext)}, set(ids))
        with (ROOT/"index.csv").open(encoding="utf-8") as f:
            table = list(csv.DictReader(f))
        self.assertEqual([r["id"] for r in table], ids)
        for r in table:
            k = r["id"]
            card = (ROOT/r["article"]).read_text(encoding="utf-8")
            for key in ("reference", "code_or_project"):
                self.assertTrue(r[key].startswith("https://"))
                self.assertIn(r[key], card)
            self.assertNotEqual(r["reference"], r["code_or_project"])
            for field in ("advantage", "limitation", "proposed_test", "code_type", "demo"):
                self.assertTrue(r[field] and r[field] in card, (k, field))
            if k in build.RELATED:
                other = (ROOT.parent/f"multimodal/models/{k}.md").read_text(encoding="utf-8")
                self.assertIn(f"../../timeseries/models/{k}.md", other)
                self.assertIn(f"../../multimodal/models/{k}.md", card)

    def test_generated(self):
        build.build(check=True)

    def test_diagrams(self):
        for r in demo.cases():
            root = ET.parse(ROOT/"diagrams"/(r["id"]+".svg")).getroot()
            self.assertEqual(root.get("viewBox"), "0 0 1400 1020")
            texts = {t.text for t in root.findall("{*}text")}
            for field in ("name", "input", "segments", "trunk", "target", "output", "side"):
                self.assertIn(r[field], texts)
            for rect in root.findall("{*}rect"):
                for axis, length, end in [("x", "width", 1400), ("y", "height", 1020)]:
                    a, w = int(rect.get(axis)), int(rect.get(length))
                    self.assertTrue(0 <= a < a+w <= end)

    def test_navigation_and_code_links(self):
        for md in ROOT.rglob("*.md"):
            for url in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
                if url.startswith("https://"):
                    continue
                file, _, tag = url.partition("#")
                dest = md.parent/file if file else md
                self.assertTrue(dest.is_file(), (md, url))
                if tag and tag[0] == "L":
                    code = dest.read_text(encoding="utf-8").splitlines()
                    self.assertEqual(code[int(tag[1:])-1], f"def {md.stem}():")
                elif tag:
                    self.assertIn(f'id="{tag}"', dest.read_text(encoding="utf-8"))

    def test_entry_points(self):
        expected = (ROOT/"synthetic.jsonl").read_text(encoding="utf-8")
        actual = subprocess.check_output([sys.executable, "-I", str(ROOT/"demo.py"), "all"], encoding="utf-8")
        self.assertEqual(expected, actual)
        self.assertEqual([json.loads(x)["id"] for x in actual.splitlines()], list(demo.PROBES))
        self.assertTrue(all(json.loads(x)["synthetic"] for x in actual.splitlines()))
        actual = subprocess.check_output([sys.executable, str(ROOT/"experiments.py")], encoding="utf-8")
        self.assertEqual(json.loads(actual), json.loads((ROOT/"controls.json").read_text()))

    def test_forecasting(self):
        self.assertEqual(demo.patchtst()["tokens"], len(range(0, 512-16+1, 8)))
        self.assertEqual(demo.chronos2()["grouped"], [2, 2])
        self.assertNotEqual(*demo.chronos2()["pooled"])
        self.assertTrue(all(t == 0 for v, t in demo.timerxl()["time_mask"]))
        a, b = demo.bolt().values()
        self.assertEqual(a["marginals"], b["marginals"])
        self.assertNotEqual(a["max_total"], b["max_total"])
        qs = demo.chronos3()["quantiles"]
        self.assertEqual(qs, sorted(qs))
        self.assertFalse(demo.chronos3()["covers_8"])
        self.assertNotIn("realized_weather", demo.t0()["available"])

    def test_biosignals(self):
        a = demo.brainomni2()
        self.assertAlmostEqual(a["original"], a["paired"])
        self.assertNotAlmostEqual(a["original"], a["labels_only"])
        self.assertNotAlmostEqual(a["original"], a["missing"])
        self.assertEqual(demo.cbramod()["by_axis"], 19*30**2 + 30*19**2)
        self.assertNotEqual(demo.panluna()["removed"], demo.panluna()["zero_filled"])
        narrow, wide = demo.heartlang().values()
        self.assertEqual(narrow["rr_ms"], wide["rr_ms"])
        self.assertEqual(narrow["rr_ms"], [800, 800])
        self.assertLess(narrow["fwhm_ms"], wide["fwhm_ms"])
        self.assertEqual(demo.clinical()["blocks"], 5760)
        self.assertGreater(demo.eegjepa()["scattered"], demo.eegjepa()["block"])

    def test_controls(self):
        data = experiments.results()
        w, s = data["identity"]["windows"], data["identity"]["subjects"]
        self.assertEqual(w["test_windows"], s["test_windows"])
        self.assertGreater(w["accuracy"], s["accuracy"])
        self.assertEqual((w["shared_subjects"], s["shared_subjects"]), (80, 0))
        self.assertEqual(data["morphology"]["rr_threshold_accuracy"], .5)
        self.assertLess(data["forecast"]["leaked_centered_mae"], data["forecast"]["trailing_mae"])
        review = (ROOT/"review.md").read_text(encoding="utf-8")
        for k in ("forecast", "montage"):
            for value in data[k].values():
                if value:
                    self.assertIn(str(value), review)
        self.assertIn(f"{s['accuracy']*100:.2f}%", review)

    def test_captions(self):
        script = (VIDEO.parent/"README.md").read_text(encoding="utf-8")
        caps = VIDEO.with_suffix(".srt").read_text(encoding="utf-8").strip().split("\n\n")
        self.assertEqual(len(caps), 32)
        def ms(t):
            h, m, s, f = map(int, re.split("[:,]", t))
            return (3600*h+60*m+s)*1000+f
        last = 0
        for i, block in enumerate(caps):
            no, span, sentence = block.splitlines()
            self.assertEqual(int(no), i+1)
            start, end = map(ms, span.split(" --> "))
            self.assertTrue(last <= start < end <= 152000)
            self.assertEqual(start//19000, i//4)
            self.assertIn(sentence, script)
            last = end

    @unittest.skipUnless(shutil.which("ffprobe"), "optional ffprobe")
    def test_video_streams(self):
        meta = json.loads(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_chapters", "-show_streams", "-show_format", "-of", "json", str(VIDEO)]))
        self.assertEqual(len(meta["chapters"]), 8)
        self.assertAlmostEqual(float(meta["format"]["duration"]), 152, delta=.1)
        streams = {s["codec_type"]: s for s in meta["streams"]}
        self.assertEqual(streams["audio"]["codec_name"], "aac")
        v = streams["video"]
        self.assertEqual((v["codec_name"], v["width"], v["height"], int(v["nb_frames"])),
                         ("h264", 1920, 1080, 3648))


if __name__ == "__main__":
    unittest.main()
