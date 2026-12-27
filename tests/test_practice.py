import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path
from practice import build, cost, mechanisms


class Practice(unittest.TestCase):
    def test_inventory(self):
        rows = list(build.rows())
        self.assertEqual(len({r['key'] for r in rows}),270)
        for r in rows:
            self.assertTrue((cost.ROOT / r["article"].removeprefix(build.ORIGIN)).is_file())
            self.assertTrue(r['source'].startswith("https://"))
            if r["route"] == "介面":
                self.assertEqual(r["interaction"],"內部未確認")
        for p, data in build.outputs():
            self.assertEqual(p.read_text(encoding="utf8"), data)
        for md in build.HERE.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)",md.read_text()):
                if not link.startswith("https:"):
                    self.assertTrue((md.parent / link.split("#")[0]).exists(), link)

    def test_limits(self):
        settings={c["id"]:c for c in cost.presets()}
        self.assertEqual(len(settings),11)
        for k, n in [("llama-3",512),("phi-3",1536),("phi-4",800),("qwen-2",224),
                     ("deepseek-v3",274.5),("nanbeige-42",704)]:
            self.assertEqual(cost.estimate(settings[k])["kv_bytes"],n*2**20)
        self.assertEqual(cost.estimate(settings["nanbeige-42"],262144)["kv_bytes"],44*2**30)
        self.assertEqual(cost.estimate(settings["mistral"],8192)["kv_bytes"],512*2**20)
        self.assertIsNone(cost.estimate(settings["deepseek-v3"])["prefill_macs"])
        self.assertEqual(cost.estimate(settings["mixtral"])["ideal_batch_cap"],0)
        for opts in (dict(generated=1), dict(batch=0),dict(kv_bits=4),dict(reserve_gib=24),
                     dict(memory_gib=float("nan")),dict(batch=1.1)):
            with self.assertRaises(ValueError):
                cost.estimate(settings["phi-3"],**opts)

    @unittest.skipUnless(shutil.which("node"),"Node is optional")
    def test_js_python(self):
        html=(build.HERE/"Atlas-Lab.html").read_text()
        js=html[html.index("function compute("):html.index("function update()")]
        cases=[]
        expected=[]
        for c in cost.presets():
            for n in (512, c["limit"]-17):
                cases.append([c,n,2,4,8,48,2,17])
                x=cost.estimate(c,n,2,4,8,48,2,17)
                expected.append([x['weights_bytes'],x['kv_bytes'],x['calls'],x['stored'],
                                 x['ideal_batch_cap'],x['prefill_macs'],x['decode_macs']])
        js+="\nconsole.log(JSON.stringify("+json.dumps(cases)+".map(a=>{const r=compute(...a);return [r.W,r.V*2,r.H,r.L,r.cap,r.pre,r.dec]})))"
        actual=json.loads(subprocess.check_output(["node","-e",js]))
        for a,b in zip(actual,expected,strict=True):
            self.assertEqual(a[:5],b[:5])
            for i in (5,6):
                if b[i] is None:
                    self.assertIsNone(a[i])
                else:
                    self.assertAlmostEqual(a[i]/b[i],1.,places=12)

    def test_mechanisms(self):
        r=mechanisms.examples()
        self.assertLess(r["gqa"]["max_error"],1e-12)
        self.assertLess(r["norm"]["ln_shift"],1e-12)
        self.assertGreater(r["norm"]["rms_shift"],0.1)
        self.assertGreater(r["collapse"]["flat_infonce"],r["collapse"]["infonce"])
        self.assertEqual(r["moe"]["top1_load"],[12,0,0])
        for name in r:
            if name.endswith("_error"):
                self.assertLess(r[name],1e-11,name)
