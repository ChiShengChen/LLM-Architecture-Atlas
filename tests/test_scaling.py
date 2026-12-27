import copy
import json
import math
import re
from unittest import TestCase
from xml.etree import ElementTree as ET
from scaling import fit, render, protocol, compute


class Scaling(TestCase):
    def test_true_law_and_no_leakage(self):
        n = [50,100,150,250]
        d = [2,7,21,49,62]
        grid = {(x,y):5*x**(-.24)*y**(-.13) for x in n for y in d}
        a = fit.assess(n,d,grid)
        self.assertLess(a["metrics"]["all"]["prediction"], 1e-12)
        self.assertAlmostEqual(a["fit"]["alpha"],.24)
        self.assertAlmostEqual(a["fit"]["beta"],.13)
        shifted = {k:(v*4 if k[0]==max(n) or k[1]==max(d) else v) for k,v in grid.items()}
        b = fit.assess(n,d,shifted)
        self.assertEqual(a["fit"],b["fit"])
        self.assertEqual([r["carry"] for r in a["points"]],[r["carry"] for r in b["points"]])
        for x in [0, -1, float('inf'), float("nan")]:
            with self.assertRaises(ValueError):
                fit.assess(n,d,{**grid,(50,2):x})
        del grid[50,2]
        with self.assertRaises(ValueError):
            fit.assess(n,d,grid)

    def test_pinned_log_fields(self):
        x = fit.read("pythia")
        inputs = protocol.inputs()
        self.assertEqual(len(inputs),45)
        self.assertEqual(len(x["rows"]),42)
        for r in x["rows"]:
            name=f'{r["size"]}_step{r["step"]}.json'
            self.assertEqual(name,r["file"])
            self.assertIn("/zero-shot/"+name,inputs[name]["url"])
            self.assertTrue(0<=r["accuracy"]<=1 and r["ppl"]>1 and r["ppl_se"]>0)
        for r in inputs.values():
            self.assertRegex(r["url"],"/[0-9a-f]{40}/")
            self.assertRegex(r["sha256"],"^[0-9a-f]{64}$")
        self.assertEqual(fit.author(x)["metrics"]["all"]["count"],12)

    def test_cpu_grid(self):
        base = fit.read("byte")
        self.assertEqual(len(base["runs"]),20)
        self.assertEqual(sum(len(r["curve"]) for r in base["runs"]),120)
        self.assertEqual(fit.byte(base)["metrics"]["all"]["count"],10)
        self.assertEqual(base["context"],protocol.CONTEXT)
        self.assertEqual(base["eval_blocks"],protocol.EVAL_BLOCKS)
        invalid = copy.deepcopy(base)
        invalid["runs"][0]["curve"][0]["test_nll"]=0
        with self.assertRaises(ValueError):
            fit.byte(invalid)
        for r in base["runs"]:
            self.assertTrue(all(p["validation_nll"]>0 for p in r["curve"]))
            self.assertTrue(r["curve"][-1]["test_nll"]>0)

    def test_compute(self):
        a, b=fit.read("byte"),fit.read("matched")
        check=fit.matched(a,b)
        self.assertEqual(len(check["rows"]),30)
        self.assertLess(check["max_gap"],.013)
        self.assertGreater(check["overlap"],0)
        for r in check["rows"]:
            self.assertEqual(r["estimate"],compute.cost(r["width"],r["step"],r["method"]))
        b["runs"][0]["curve"][0]["validation_nll"] += .1
        with self.assertRaises(ValueError):
            fit.matched(a,b)

    def test_rebuild(self):
        for path, content in render.files():
            self.assertEqual(path.read_text(),content)
        ET.parse(fit.ROOT/"grid.svg")
        for md in fit.ROOT.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)",md.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((md.parent/link.split("#")[0]).exists(),link)


class Numerical(TestCase):
    def test_causal_decoder(self):
        import torch
        from scaling import train
        torch.set_num_threads(1)
        torch.manual_seed(5)
        for d in protocol.WIDTHS:
            m=train.Decoder(d)
            x=torch.randint(0,256,(3,32))
            y=x.clone()
            y[:,18:]=(y[:,18:]+7)%256
            self.assertTrue(torch.equal(m(x)[:,:18],m(y)[:,:18]))
            self.assertGreater(train.loss(m,x).item(),0)

    def test_disjoint_windows(self):
        from scaling.train import blocks
        data=bytes(range(195))
        rows, h=blocks(data,3,2)
        self.assertEqual(len(set(rows.flatten().tolist())),195)
        self.assertEqual(h,blocks(data,3,2)[1])
        with self.assertRaises(ValueError):
            blocks(data,4,2)
