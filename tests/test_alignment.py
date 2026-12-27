import math
import re
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree as ET

from alignment import oracle, report


class Fusion(TestCase):
    def test_finite_counterexamples(self):
        case = oracle.examples()
        self.assertEqual(case["redundant"]["conditional_information"], 0)
        self.assertEqual(case["irrelevant"]["conditional_information"], 0)
        self.assertEqual(case["complement"]["squared"], [.25,.25,.25,0])
        self.assertAlmostEqual(case["complement"]["conditional_information"], math.log(2))
        self.assertAlmostEqual(case["fixed_blend"]["gain"], -.12)

    def test_paired_results(self):
        data = report.read()
        self.assertEqual(len(data), 11)
        for name, r in data.items():
            self.assertEqual(r["draws"], 5000)
            self.assertEqual(set(r["loss"]), set(report.ARMS))
            self.assertTrue(all(math.isfinite(v) and v>=0 for v in r["loss"].values()))
            for k in ("a","b","wrong"):
                diff, lo, hi = r[k+"_minus_joint"]
                self.assertLessEqual(lo,hi)
                self.assertAlmostEqual(diff, r["loss"]["wrong_b" if k=="wrong" else k]-r["loss"]["joint"])
            if "ETT" in name:
                self.assertEqual((r["units"],r["horizon"],r["block"]),
                                 (120*r["day"]//24,24,7*r["day"]//24))
                if name.startswith("val-"):
                    self.assertEqual(r["units"],r["validation_origins"])
                    for row in r["choice"]:
                        vals=row["validation_mse"]
                        self.assertEqual(row["alpha"],10**vals.index(min(vals)))
            else:
                self.assertEqual(r["units"],{"eeg":9,"image":1000,"ecg":120}[name])
                self.assertTrue(all(0<=v<=1 for v in r["secondary"].values()))
        self.assertAlmostEqual(data["image"]["secondary"]["a"],.721)

    def test_report_and_diagram(self):
        self.assertEqual(report.render(report.read()),(report.HERE/"tables.md").read_text())
        root = ET.parse(report.HERE/"flow.svg").getroot()
        self.assertTrue(root.tag.endswith("svg"))
        for md in report.HERE.glob("*.md"):
            text = md.read_text()
            self.assertNotIn(chr(92)*2+"mid", text)
            for link in re.findall(r"\]\(([^)]+)\)",text):
                if not link.startswith("https://"):
                    self.assertTrue((md.parent/link.split("#")[0]).exists(),link)
