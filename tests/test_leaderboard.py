import copy
import csv
import hashlib
import json
import re
import unittest
from leaderboard import build, catalog


class Ranking(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=build.freeze(catalog.catalog())
        cls.boards={b["id"]:b for b in cls.data["boards"]}

    def test_published_snapshot(self):
        for path,actual in build.outputs():
            self.assertEqual(path.read_text(), actual, path.name)
        with (build.HERE/"scores.csv").open(encoding="utf8",newline="") as stream:
            rows=list(csv.DictReader(stream))
        self.assertEqual(len(rows),self.data["count"])
        self.assertEqual(len(rows),len({(r["id"],r["method"]) for r in rows}))
        for r in rows:
            match=[x for x in self.boards[r["id"]]["rows"] if x["model"]==r["method"]]
            self.assertEqual(match[0]["value"], float(r["value"]))
            self.assertEqual(match[0]["rank"],int(r["rank"]))
            self.assertEqual(r["sha256"],self.data["sources"][r["source"]])
        for rel,checksum in self.data["sources"].items():
            self.assertEqual(hashlib.sha256((build.ROOT/rel).read_bytes()).hexdigest(),checksum)
        self.assertEqual(self.data,json.loads((build.HERE/"scores.json").read_text()))

    def test_arms_do_not_cross(self):
        checks={"bnci-zero":8,"bnci-k32":5,"physio-k30":5,"physio-within":9,"etth1-48":5,
                "cifar-prompt":2,"views-image":2,"byte-end":5,"pythia-143000":7}
        for key,minimum in checks.items():
            b=self.boards[key]
            self.assertGreaterEqual(len(b["rows"]),minimum)
            self.assertEqual(b["rows"][0]["rank"],1)
        self.assertNotIn("physio-k32",self.boards)
        matched=[b for k,b in self.boards.items() if k.startswith("compute-")]
        self.assertEqual(len(matched),6)
        self.assertTrue(all(len(b["rows"])==5 for b in matched))
        self.assertEqual(self.boards["byte-end"]["rows"][0]["model"],"d=128")
        self.assertEqual(self.boards["bnci-zero"]["rows"][0]["model"],"EEGPT")
        self.assertTrue(all(r["model"]!="文字" for r in self.boards["views-image"]["rows"]))
        for key,b in self.boards.items():
            if key.startswith("physio-"):
                eegpt=next(x for x in b["rows"] if x["model"]=="EEGPT")
                self.assertEqual(eegpt["exposure"],"overlap")
            if key.startswith("pythia-"):
                self.assertTrue(all(x["evidence"]==catalog.EXTERNAL for x in b["rows"]))
            scores=[x["value"] for x in b["rows"]]
            self.assertEqual(scores,sorted(scores,reverse=b["direction"]=="max"))
            self.assertNotIn("錯配", " ".join(x["model"] for x in b["rows"]))

    def test_bad_inputs(self):
        for bad in [dict(value=float("nan")),dict(value=1.2),dict(value=True),
                    dict(interval=[.6,.1]),dict(exposure="overlap",note=""),
                    dict(exposure="unspecified"),dict(evidence=catalog.EXTERNAL)]:
            b=copy.deepcopy(self.boards["bnci-zero"])
            b["rows"][0].update(bad)
            with self.assertRaises(ValueError):
                build.rank(b)
        for label in ("<script>", "=1+1", "@value", "bad|label", "bad\nlabel"):
            b=copy.deepcopy(self.boards["bnci-zero"])
            b["rows"][0]["model"]=label
            with self.assertRaises(ValueError):
                build.freeze([b])
        with self.assertRaises(ValueError):
            build.freeze([self.boards["wiki-32"]]*2)
        with self.assertRaises(ValueError):
            build.file_hash("../README.md")

    def test_ties(self):
        b=copy.deepcopy(self.boards["bnci-zero"])
        b["rows"][1]["value"]=b["rows"][0]["value"]
        self.assertEqual([x["rank"] for x in build.rank(b)["rows"]][:3],[1,1,3])
        b["rows"][1]["model"]=b["rows"][0]["model"]
        with self.assertRaises(ValueError):
            build.rank(b)

    def test_markdown_and_html(self):
        home=(build.HERE/"README.md").read_text()
        for key in self.boards:
            self.assertEqual(home.count(f'id="{key}"'),1)
        anchors=set(re.findall(r'id="([^"]+)"',home))
        anchors.update(re.findall(r"^## (.+)$",home,flags=re.M))
        self.assertFalse(set(re.findall(r"\]\(#([^)]+)\)",home))-anchors)
        for doc in build.HERE.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)",doc.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((doc.parent/link.split("#")[0]).exists(), link)
        html=(build.HERE/"Atlas-Rank.html").read_text()
        self.assertNotIn("@@",html)
        self.assertNotIn("<script src=",html)
        obj=html.split("const data=",1)[1].split(', base="',1)[0]
        self.assertEqual(json.loads(obj),self.data)
        self.assertNotIn("by_subject",html)
        self.assertNotIn("patient_id",html)


if __name__=="__main__":
    unittest.main()
