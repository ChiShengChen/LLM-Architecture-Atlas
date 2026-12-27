"""Rebuild all time-series pages, diagrams, reference table and example results."""
import argparse
import csv
import io
import json
from pathlib import Path

if __package__:
    from . import demo, draw, experiments
else:
    import demo, draw, experiments

ROOT = Path(__file__).resolve().parent
TRACKS = {
    "features": "表示學習與切段",
    "forecast": "單序列、長歷史與機率預測",
    "multi": "多變量、共變量與條件預測",
    "eeg": "EEG 腦波與跨感測器學習",
    "ecg": "ECG 心電訊號與波形",
    "bio": "跨訊號、光學脈波與睡眠",
}
RELATED = {"neurolm", "merl", "leaf", "brainomni", "brainomni2"}
WATCH = {"features": "00:00", "forecast": "00:19", "multi": "00:57",
         "eeg": "01:16", "ecg": "01:35", "bio": "01:54"}


def profile(r, source, track, number):
    k, name, group = r["id"], r["name"], r["group"]
    nav = [f'[← {TRACKS[group]}](../README.md#{group})', "[綜述與證據](../review.md)"]
    i = track.index(r)
    if i:
        nav.append(f'[上一篇]({track[i-1]["id"]}.md)')
    if i+1 < len(track):
        nav.append(f'[下一篇]({track[i+1]["id"]}.md)')
    if k in RELATED:
        nav.append(f"[多模態角度](../../multimodal/models/{k}.md)")
    refs = [f'- {source["kind"]}　[{source["title"]}]({source["ref"]})',
            f'- {source["role"]}　[{source["code"].split("://")[1].split("/blob/")[0]}]({source["code"]})']
    if "extra" in source:
        label, url = source["extra"]
        refs.append(f"- 延伸　[{label}]({url})")
    if "config" in source:
        refs.append(f'- [權重版本與模型規格]({source["config"]})')
    fn = demo.PROBES[k]
    sample = json.dumps(demo.report(k)["result"], ensure_ascii=False, indent=2, allow_nan=False)
    return f"""# {name}　·　{r['topic']}

{'　·　'.join(nav)}

**TS {number:02d}　/　{r['year']}**　·　[影片筆記 {WATCH[group]}](../video/README.md)　·　[下載 SVG](../diagrams/{k}.svg)

{r['mechanism']}

## 官方論文與程式

{chr(10).join(refs)}

[![{name} architecture](../diagrams/{k}.svg)](../diagrams/{k}.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 {r['side']}。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | {r['benefit']} |
| 限制 | {r['limit']} |
| 建議驗證 | {r['test']} |

## Python 最小實驗

{fn.__doc__}

```bash
python timeseries/demo.py {k}
```

[定位到實作](../demo.py#L{fn.__code__.co_firstlineno})　·　[四組跨架構對照](../experiments.py)

```json
{sample}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
"""


def outputs():
    rows = demo.cases()
    refs = json.loads((ROOT/"sources.json").read_text(encoding="utf-8"))
    assert [r["id"] for r in rows] == list(demo.PROBES)
    assert set(refs) == set(demo.PROBES)
    assert set(TRACKS) == {r["group"] for r in rows}
    out = {}
    home = [(ROOT/"intro.md.in").read_text(encoding="utf-8").rstrip()]
    sheet = io.StringIO()
    writer = csv.writer(sheet, lineterminator="\n")
    writer.writerow(["id", "year", "model", "track", "question", "advantage", "limitation", "proposed_test",
                     "reference_type", "title", "reference", "code_type", "code_or_project", "extra_title",
                     "extra_url", "configuration", "article", "diagram", "demo"])
    number = 0
    for group, title in TRACKS.items():
        track = [r for r in rows if r["group"] == group]
        table = ["| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |", "|---|---|---|---|---|"]
        for r in track:
            k = r["id"]
            s = refs[k]
            number += 1
            path, svg = f"models/{k}.md", f"diagrams/{k}.svg"
            out[path] = profile(r, s, track, number)
            out[svg] = draw.diagram(r, number)
            table.append(f'| {r["year"]} | [{r["name"]}]({path}) | {r["topic"]} | [{s["kind"]}]({s["ref"]}) · [{s["role"]}]({s["code"]}) | `{k}` |')
            writer.writerow([k, r["year"], r["name"], title, r["topic"], r["benefit"], r["limit"], r["test"],
                             s["kind"], s["title"], s["ref"], s["role"], s["code"], *s.get("extra", ("", "")),
                             s.get("config", ""), path, svg, f"python timeseries/demo.py {k}"])
        home.extend([f'<a id="{group}"></a>\n\n### {title}　·　{len(track)} 篇', "\n".join(table)])
    home.append("""## 更新方式

修改 [篇目資料](catalog.tsv)、[來源](sources.json)、[首頁導讀](intro.md.in)、[示範函式](demo.py) 或 [圖形程式](draw.py)，執行 `python timeseries/build.py`，再用 `--check` 核對生成檔。綜述與影片筆記獨立編寫。""")
    out["README.md"] = "\n\n".join(home)+"\n"
    out["index.csv"] = sheet.getvalue()
    out["controls.json"] = json.dumps(experiments.results(), indent=2, allow_nan=False)+"\n"
    out["synthetic.jsonl"] = "".join(json.dumps(demo.report(k), ensure_ascii=False, allow_nan=False)+"\n"
                                     for k in demo.PROBES)
    return out


def build(check=False):
    bad = []
    files = outputs()
    for rel, data in files.items():
        path = ROOT/rel
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != data:
                bad.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data, encoding="utf-8", newline="\n")
    if bad:
        raise SystemExit("Out of date: "+", ".join(bad))
    print(f"{'Verified' if check else 'Built'} {len(files)} files for {len(demo.PROBES)} time-series profiles")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)
