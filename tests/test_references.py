"""Cross-check the machine-readable and human-readable source lists, offline."""
import csv
import json
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit

from atlas import MODELS, ROOT
from tools.build import build, links


class References(unittest.TestCase):
    def test_required_fields_and_source_roles(self):
        for key, row in MODELS.items():
            with self.subTest(model=key):
                source = row["official"]
                self.assertNotEqual(source["publication"]["url"], source["code"]["url"])
                for ref in links(row):
                    self.assertTrue(ref["type"].strip() and ref["title"].strip())
                    url = ref["url"]
                    parsed = urlsplit(url)
                    self.assertEqual(parsed.scheme, "https")
                    self.assertTrue(parsed.hostname)
                    self.assertIsNone(parsed.username)
                    self.assertNotRegex(url, r"[<>()\s]")
                if row["status"] == "interface":
                    self.assertEqual(source["code"]["type"], "Python SDK")
                self.assertNotIn("config.json", source["code"]["url"])
                self.assertNotIn("arxiv.org", source["code"]["url"])

    def test_markdown_and_csv(self):
        home = (ROOT / "README.md").read_text("utf-8")
        index = (ROOT / "docs/official.md").read_text("utf-8")
        with (ROOT / "data/comparison.csv").open(encoding="utf-8", newline="") as stream:
            table = {r["id"]: r for r in csv.DictReader(stream)}
        for key, row in MODELS.items():
            with self.subTest(model=key):
                md = (ROOT / f"models/{key}.md").read_text("utf-8")
                self.assertNotIn(r"\n", md)
                self.assertLess(md.index("## 官方論文與程式"), md.index("[!["))
                for ref in links(row):
                    self.assertIn(f"]({ref['url']})", md)
                a, = [line for line in home.splitlines() if line.startswith("| [") and f"](models/{key}.md)" in line]
                b, = [line for line in index.splitlines() if f"](../models/{key}.md)" in line]
                for name in ["publication", "code", "weights"]:
                    item = row["official"].get(name, {})
                    for field in ("type", "title", "url"):
                        self.assertEqual(table[key][name+"_"+field], item.get(field, ""))
                    if item:
                        self.assertIn(f"]({item['url']})", b)
                        if name != "weights":
                            self.assertIn(f"]({item['url']})", a)
                self.assertIn(f"](../examples/{key}.py)", b)

    def test_offline_payload(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "atlas.html"
            build(check=True, html=path)
            doc = path.read_text("utf-8")
        raw = re.search(r'<script id="data" type="application/json">(.*?)</script>', doc, re.S)
        items = json.loads(raw[1])
        self.assertEqual([row["id"] for row in items], list(MODELS))
        for item in items:
            self.assertEqual(item["official"], MODELS[item["id"]]["official"])
            self.assertEqual(item["svg"], (ROOT / "diagrams" / (item["id"]+".svg")).read_text("utf-8"))

    def test_version_scope(self):
        ref = MODELS["deepseek-r1"]["official"]
        self.assertTrue(ref["publication"]["url"].endswith("/2501.12948"))
        self.assertTrue(any(x["type"] == "基座論文" and x["url"].endswith("/2412.19437")
                            for x in ref["more"]))
        self.assertIn("llama_v1/", MODELS["llama"]["official"]["code"]["url"])
        self.assertIn("1214/", MODELS["deepseek-v41"]["official"]["code"]["url"])
        self.assertEqual(MODELS["qwen-4"]["official"]["publication"]["type"], "模型卡")

    def test_glm_schedule(self):
        from demo import run
        config = MODELS["glm-54"]["config"]
        self.assertEqual(config["prefix"] + config["repeated"] + config["suffix"], config["layers"])
        out = run("glm-54")
        self.assertEqual(out["reference_shared_segment_visits"], 56)
        self.assertEqual(out["reference_total_visits"], 106)
        self.assertEqual(out["stack_calls"], 2)


if __name__ == "__main__":
    unittest.main()
