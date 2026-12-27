import csv
import json
import re
import runpy
import unittest
from urllib.parse import urlparse
from unittest.mock import patch
from xml.etree import ElementTree as ET

import torch
from atlas import MODELS, ROOT, kv_bytes, structural
from atlas.interfaces import prepare, scenario, exercise
from atlas.network import Tiny
from atlas.layers import D, Experts, block_screen, delta_scan, mask, rotate
from labs.loop_depth import experiment

torch.set_num_threads(1)


class Catalog(unittest.TestCase):
    def test_metadata(self):
        self.assertEqual(len(MODELS), 152)
        self.assertEqual(sum(map(structural,MODELS.values())),91)
        self.assertEqual(len(MODELS),len(json.loads((ROOT/'data/models.json').read_text())))
        for i, m in MODELS.items():
            with self.subTest(i=i):
                self.assertRegex(i, r"^[a-z0-9-]+$")
                self.assertTrue(m["sources"])
                for url in m["sources"]:
                    self.assertEqual(urlparse(url).scheme,"https")
                    self.assertTrue(urlparse(url).netloc)
                for f in ("description","advantage","limitation"):
                    self.assertGreater(len(m[f]),10)
                c=m['config']
                if not structural(m):
                    self.assertFalse(c.keys() - {"limit"})
                if "kv" in c:
                    self.assertEqual(c["q"] % c["kv"],0)
                if "top" in c:
                    self.assertLessEqual(c["top"],c["experts"])
                self.assertTrue(all(n >= 0 if k == "dense" else n > 0 for k,n in c.items() if n is not None))

    def test_artifacts(self):
        for folder,ext in (("diagrams","svg"),("examples","py"),("models","md")):
            self.assertEqual({p.stem for p in (ROOT/folder).glob("*."+ext)},set(MODELS))
        with (ROOT/"data/comparison.csv").open() as stream:
            self.assertEqual([r["id"] for r in csv.DictReader(stream)],list(MODELS))

    def test_vector_diagrams(self):
        seen=set()
        for i, m in MODELS.items():
            doc = ET.parse(ROOT/"diagrams"/(i+".svg")).getroot()
            self.assertEqual(doc.get("viewBox"),"0 0 1180 1280")
            self.assertEqual(doc[0].text, m["name"])
            seen.add(ET.tostring(doc))
            for obj in doc.iter():
                self.assertNotIn(obj.tag.split('}')[-1],{"script","image","foreignObject"})
                if "font-size" in obj.attrib:
                    self.assertGreaterEqual(float(obj.get("font-size")),10)
                if "points" in obj.attrib:
                    for pt in obj.get("points").split():
                        x,y=map(float,pt.split(","))
                        self.assertTrue(0<=x<=1180 and 0<=y<=1280)
        self.assertEqual(len(seen),len(MODELS))

    def test_local_links(self):
        for md in [ROOT/"README.md",*ROOT.glob("models/*.md"),*ROOT.glob("docs/*.md")]:
            for ref in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',md.read_text()):
                link = (ref[0] or ref[1]).split("#")[0]
                if link and not link.startswith("https://"):
                    self.assertTrue((md.parent/link).exists(),(md.name,link))

    def test_analytic_counts(self):
        for key, value in (("phi-3",1536),("phi-4",800),("llama-3",512),("qwen-2",224)):
            c = MODELS[key]["config"]
            self.assertEqual(kv_bytes(c,4096)*c["layers"],value*2**20)
        self.assertNotIn("kv",MODELS["deepseek-v3"]["config"])

    def test_full_depth(self):
        report=experiment()
        self.assertEqual(report["physical_blocks"],22)
        self.assertEqual(report["block_calls"],44)
        self.assertEqual(report["reference_full_separate_kv_GiB"],44)
        self.assertEqual(report["toy_shared_stack_parameters"],3079296)
        self.assertLess(report["max_gradient_sum_error"],1e-8)


class Operators(unittest.TestCase):
    def test_window(self):
        self.assertEqual(mask(6,window=3).sum(1).tolist(),[1,2,3,3,3,3])
        self.assertTrue(mask(6,causal=False).all())

    def test_sparse_no_leak(self):
        score=torch.randn(1,1,11,11)
        valid=mask(11)
        changed=score.masked_fill(~valid,1e6)
        self.assertTrue(torch.equal(block_screen(score,valid,3,2),block_screen(changed,valid,3,2)))

    def test_rotations(self):
        x=torch.randn(2,4,13,8)
        torch.testing.assert_close(x.norm(dim=-1),rotate(x).norm(dim=-1))
        torch.testing.assert_close(x[...,4:],rotate(x,.5)[...,4:])

    def test_dispatch_matches_dense_reference(self):
        for key in ["mixtral","deepseek-v3","switch","mistral-5-nano"]:
            net=Experts(MODELS[key])
            x=torch.randn(2,3,D)
            y=net(x)
            weights, ids = net.router(x).softmax(-1).topk(net.k)
            if net.k>1:
                weights=weights/weights.sum(-1,keepdim=True)
            routes=x.new_zeros(2,3,len(net.bank)).scatter(-1,ids,weights)
            dense=torch.stack([g(net.enter(x)) for g in net.bank],-2)
            ref=net.leave((dense * routes[...,None]).sum(-2)) + sum(g(x) for g in net.shared)
            torch.testing.assert_close(y,ref,atol=1e-6,rtol=1e-5)

    def test_chunk_equivalence(self):
        for d in [1,4]:
            q,k,v = [torch.randn(2,10,4) for _ in range(3)]
            seq=[q,k,v,torch.rand(2,10,d),torch.rand(2,10,1)]
            full,state=delta_scan(*seq)
            a,s=delta_scan(*(x[:,:4] for x in seq))
            b,u=delta_scan(*(x[:,4:] for x in seq),state=s)
            torch.testing.assert_close(full,torch.cat([a,b],dim=1))
            torch.testing.assert_close(state,u)

    def test_backward_one_per_kind(self):
        representatives={m["kind"]:m for m in MODELS.values() if structural(m)}
        for kind,m in representatives.items():
            with self.subTest(kind=kind):
                net=Tiny(m)
                ids=torch.arange(11)[None]
                y=net(ids,source=ids[:,:6])
                y.square().mean().backward()
                self.assertTrue(torch.isfinite(net.embedding.weight.grad).all())

    def test_future_perturbation(self):
        # Stronger intervention than changing only the last token.
        for i,m in MODELS.items():
            if not structural(m) or m["kind"] in {"enc","diffusion"}:
                continue
            with self.subTest(i=i), torch.no_grad():
                torch.manual_seed(15)
                net=Tiny(m).eval()
                ids=torch.arange(13)[None]
                alt=ids.clone()
                alt[:,6:]+=13
                src=ids[:,:5]
                torch.testing.assert_close(net(ids,src)[:,:6],net(alt,src)[:,:6],atol=1e-5,rtol=1e-5)

    def test_untied_vs_loop(self):
        x=torch.arange(11)[None]
        net=Tiny(MODELS["nanbeige-42"])
        before=sum(p.numel() for p in net.parameters())
        y=net(x)
        net.passes=1
        self.assertFalse(torch.allclose(y,net(x)))
        self.assertEqual(before,sum(p.numel() for p in net.parameters()))


class Entrypoints(unittest.TestCase):
    @patch("urllib.request.build_opener",side_effect=AssertionError("Network forbidden"))
    def test_all_offline(self,_):
        for i in MODELS:
            with self.subTest(i=i):
                module=runpy.run_path(str(ROOT/"examples"/(i+".py")))
                self.assertEqual(module["MODEL_ID"],i)
                result=module["experiment"]()
                json.dumps(result,allow_nan=False)

    def test_api_contracts(self):
        live=[m for m in MODELS.values() if m.get("api")]
        self.assertEqual(len(live),12)
        for m in live:
            url,headers,body=prepare(m,scenario(m)["prompt"])
            self.assertTrue(url.startswith("https://"))
            self.assertNotIn("Authorization",headers)
            self.assertEqual(body["model"],m["api"])
            self.assertIn("messages" if m["org"]=="Anthropic" else "input",body)
        with self.assertRaises(ValueError):
            prepare(MODELS["gpt-4"],"example")

    def test_contract_negative_cases(self):
        for m in MODELS.values():
            if not structural(m):
                for seed in range(10):
                    self.assertTrue(exercise(m,seed=seed)["negative_rejected"])


if __name__=="__main__":
    unittest.main()
