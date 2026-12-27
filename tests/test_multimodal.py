"""Standard library checks, including behavior distinct from rendered examples."""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from xml.etree import ElementTree as ET

from multimodal import build, demo

ROOT = build.ROOT


class MultimodalAtlas(unittest.TestCase):
    def test_inventory(self):
        rows = demo.cases()
        self.assertEqual(len(rows), 49)
        self.assertEqual(set(r["track"] for r in rows), set(build.TRACKS))
        self.assertEqual([r["id"] for r in rows], list(demo.PROBES))
        self.assertEqual(len(set(demo.PROBES.values())), len(rows))
        self.assertEqual(sum(r["style"] == "api" for r in rows), 7)
        self.assertTrue(all(r["probe"].strip() for r in rows))
        build.build(check=True)

    def test_official_sources_and_diagrams(self):
        with (ROOT/"index.csv").open(encoding="utf-8") as f:
            records = {r["id"]: r for r in csv.DictReader(f)}
        self.assertEqual(set(records), set(demo.PROBES))
        for k, r in records.items():
            with self.subTest(case=k):
                text = (ROOT/r["profile"]).read_text(encoding="utf-8")
                xml = (ROOT/r["diagram"]).read_text(encoding="utf-8")
                svg = ET.fromstring(xml)
                self.assertEqual(svg.get("viewBox"), "0 0 1400 1020")
                self.assertIn(r["name"], svg.find("{*}title").text)
                self.assertNotIn("<script", xml)
                self.assertIn(f"python multimodal/demo.py {k}", text)
                self.assertIn(demo.PROBES[k].__doc__, text)
                self.assertIn("**優點**", text)
                self.assertIn("**限制**", text)
                for field in ("reference", "program", "additional"):
                    if r[field] or field != "additional":
                        self.assertTrue(r[field].startswith("https://"))
                        self.assertIn(f"]({r[field]})", text)
                if r["view"] == "api":
                    self.assertIn("SDK", r["program_type"])
                    self.assertIn("PUBLIC I/O ONLY", xml)
                    self.assertIn("stroke-dasharray", xml)
                for element in svg.findall(".//{*}rect"):
                    for field, length, limit in (("x", "width", 1400), ("y", "height", 1020)):
                        x = int(element.get(field))
                        self.assertTrue(0 <= x <= x+int(element.get(length)) <= limit)

    def test_two_way_references(self):
        for key, parent in build.PARENT.items():
            card = (ROOT.parent / "models" / f"{parent}.md").read_text(encoding="utf-8")
            self.assertIn(f"](../multimodal/models/{key}.md)", card)
            companion = (ROOT / "models" / f"{key}.md").read_text(encoding="utf-8")
            self.assertIn(f"](../../models/{parent}.md)", companion)

    def test_links(self):
        for page in [*ROOT.rglob("*.md"), ROOT.parent/"video/README.md"]:
            for href in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if href.startswith("https://"):
                    continue
                name, _, anchor = href.partition("#")
                dest = page.parent/name if name else page
                self.assertTrue(dest.is_file(), (page, href))
                if name == "../demo.py":
                    code = dest.read_text(encoding="utf-8").splitlines()
                    self.assertEqual(code[int(anchor[1:])-1], f"def {page.stem}():")

    def test_cli_runs_without_download(self):
        result = subprocess.check_output([sys.executable, "-I", str(ROOT/"demo.py"), "all"],
                                         encoding="utf-8")
        self.assertEqual(result, (ROOT/"synthetic.jsonl").read_text(encoding="utf-8"))
        samples = [json.loads(row) for row in result.splitlines()]
        self.assertEqual([p["id"] for p in samples], list(demo.PROBES))
        self.assertTrue(all(p["synthetic"] and p["result"] for p in samples))

    def test_retrieval(self):
        self.assertLess(demo.clip()["paired_loss"], demo.clip()["swapped_loss"])
        sig = demo.siglip()
        self.assertEqual(sig["1"]["pair_loss"], sig["64"]["pair_loss"])
        self.assertGreater(sig["1"]["softmax_prob"], sig["64"]["softmax_prob"])
        c = demo.colpali()
        self.assertEqual(c["blue"], c["reordered"])
        self.assertEqual(c["blue"]["bag"], c["red"]["bag"])
        self.assertLess(c["blue"]["separate"], c["red"]["separate"])
        self.assertGreater(c["blue"]["bound"], c["red"]["bound"])
        self.assertAlmostEqual(demo.imagebind()["cross"], 0)

    def test_tokens(self):
        self.assertEqual(demo.llava15()["patches"], 576)
        self.assertEqual(demo.blip2()["256"]["output"], 32)
        self.assertEqual(demo.blip2()["576"]["pairs"], 32*576)
        self.assertEqual(demo.qwen2vl()["448"], [1024, 256])
        self.assertEqual(demo.qwen3vl()["after_add"], 196)
        self.assertEqual(demo.internvl25()["with_thumbnail"], 1280)
        self.assertEqual(demo.gemma4unified()["segments_per_second"], 25)
        self.assertEqual(demo.qwen4()["qwen4"]["intermediate_rows"], 0)
        with self.assertRaises(ValueError):
            demo.positions(447, 14, 2)

    def test_time_and_signal(self):
        self.assertEqual(demo.qwen25omni(), {"on_time": "blue", "earlier": "red"})
        audio = demo.qwen3omni()
        self.assertEqual(audio["first"][:-1], audio["edited"][:-1])
        self.assertNotEqual(audio["first"][-1], audio["edited"][-1])
        roi = demo.brainomni2()
        for x, y in zip(roi["full"], roi["shuffled"]):
            self.assertAlmostEqual(x, y)
        self.assertEqual(len(roi["full"]), len(roi["missing"]))
        self.assertNotEqual(roi["full"], roi["missing"])
        self.assertNotEqual(demo.brainomni()["base"], demo.brainomni()["wrong"])
        self.assertLess(demo.pi0()["8"], demo.pi0()["1"])
        self.assertEqual(demo.geminiomni()["mae_ms"], 30)

    def test_video(self):
        path = ROOT/"video/Multimodal-FM-zh-TW.mp4"
        with path.open("rb") as f:
            self.assertEqual(f.read(8)[4:], b"ftyp")
        self.assertGreater(path.stat().st_size, 1_000_000)
        script = (path.parent/"README.md").read_text(encoding="utf-8")
        parts = path.with_suffix(".srt").read_text(encoding="utf-8").strip().split("\n\n")
        self.assertEqual(len(parts), 24)
        last = 0
        for n, part in enumerate(parts, 1):
            number, timing, words = part.splitlines()
            self.assertEqual(int(number), n)
            self.assertIn(words, script)
            def seconds(clock):
                h, m, s = clock.replace(",", ".").split(":")
                return int(h)*3600+int(m)*60+float(s)
            start, end = map(seconds, timing.split(" --> "))
            self.assertTrue(last <= start < end <= 114)
            self.assertEqual(int(start//19), (n-1)//4)
            last = end


if __name__ == "__main__":
    unittest.main()
