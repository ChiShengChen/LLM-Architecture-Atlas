"""Compile the repository and optional offline reader from the curated catalog."""
import argparse
import csv
from html import escape
from io import StringIO
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atlas import MODELS, ROOT, LABELS, depth, heads, size, structural, routed
from atlas.guide import lesson
from atlas.poster import Sheet

FIELDS = {"layers":"層數", "width":"主線寬度", "q":"Q 頭", "kv":"KV 頭", "head":"每頭寬度",
          "ff":"中間維度", "vocab":"詞表列數", "limit":"位置欄位", "passes":"執行趟數",
          "experts":"候選專家", "top":"每次選取", "shared":"共享專家", "dense":"稠密前綴層數",
          "window":"局部視窗", "latent":"KV 潛在維度", "index":"索引預算",
          "expert_latent":"專家潛在維度", "prefix":"前段層數", "repeated":"共用區段層數", "suffix":"尾段層數", "global_kv":"全域 KV 頭",
          "global_head":"全域每頭寬度", "mla_rope":"位置鍵維度"}


def facts(m):
    c = m["config"]
    names = FIELDS.copy()
    if m.get("limit_type"):
        names["limit"]="公告上下文或輸入量級"
    if m["kind"]=="seq":
        names["layers"]="編碼與解碼各自層數"
    elif c.get("passes"):
        names["layers"]="獨立層數"
    if c.get("experts"):
        names["ff"]="每專家中間維度"
    if "global_kv" in c:
        names["kv"],names["head"]="局部 KV 頭","局部每頭寬度"
    if m["kind"] in {"delta","qsa","nemotron","conv","hybrid","kdsa","kda"}:
        for f in ["q","kv","head"]:
            names[f]="注意力分支 "+names[f]
    if m["id"]=="nemotron-3-nano":
        names["layers"]="排程操作數"
    if m["id"]=="qwen-4":
        names["index"]="索引 token 預算"
    return [[label,size(c[k])] for k,label in names.items() if k in c]


def links(m):
    info = m["official"]
    return [info["publication"], info["code"], *([info["weights"]] if "weights" in info else []),
            *info.get("more", [])]


def anchor(item, label=None):
    if not item:
        return "—"
    label = (label or item["title"]).replace("|", "∣")
    return f"[{label}]({item['url']})"


def official_section(m):
    lines = ["## 官方論文與程式", ""]
    lines.extend(f"- **{item['type']}**　{anchor(item)}" for item in links(m))
    note = m["official"].get("note")
    if note:
        lines.extend(["", note])
    lines.extend(["", "[全部模型的官方連結](../docs/official.md) · "
                  f"[本圖鑑的 Python 示範](../examples/{m['id']}.py)"])
    return "\n".join(lines)


def official_index(models):
    page = ["# 官方論文與程式總表", "",
            "[回圖鑑](../README.md) · [比較表 CSV](../data/comparison.csv) · [資料定義](method.md)", "",
            "點模型名稱可看單篇筆記、原始文獻全名和相關家族報告。點文獻、程式或權重欄可直達外部來源。",
            "模型實作可以閱讀網路本體，部分實作只含特定模組。官方專案可能只提供部署方式。"
            "Python SDK 只含服務用戶端，歷史版本可能已停用。權重欄的「—」表示沒有在本表列出對應檢查點。", "",
            "　·　".join(f"[{y}](#{y})" for y in sorted({m["year"] for m in models}))]
    year = None
    for m in models:
        if year != m["year"]:
            year = m["year"]
            page += ["", f"## {year}", "", "| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |",
                     "|---|---|---|---|---|"]
        key, o = m["id"], m["official"]
        pub, code, wt = o["publication"], o["code"], o.get("weights")
        identifier = pub["url"].split("/abs/")[-1] if pub["url"].startswith("https://arxiv.org/abs/") else ""
        label = pub["type"] + (" · " + identifier if identifier else "")
        values = [f"[{m['name']}](../models/{key}.md)", anchor(pub, label), anchor(code, code["type"]),
                  anchor(wt, wt["type"] if wt else None), f"[Python](../examples/{key}.py)"]
        page.append("| " + " | ".join(values) + " |")
    return "\n".join(page) + "\n"


def cite(u):
    domain = urlsplit(u).netloc.replace("www.","")
    path = urlsplit(u).path.strip("/")
    if "huggingface.co" in domain:
        if "/blob/" in path:
            return " / ".join([path.split("/blob/")[0], path.split("/")[-1]])
        if not path.startswith(("blog/", "docs/")):
            return "模型卡 · "+path
    if "arxiv" in domain:
        return "arXiv · "+path.split("/")[-1]
    return domain+" · "+path.split("/")[-1].replace("-"," ")


def example(m):
    # The runnable examples are small clients of the shared implementations.
    key = m["id"]
    case = f'''"""Run from any directory. {m["name"]} / {m["feature"]}.
{lesson(m)}
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atlas import MODELS
from demo import main, run

MODEL_ID = "{key}"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
'''
    c = m["config"]
    if structural(m):
        case += '    assert result["output"] == [1, 12, 67]\n'
        if m["kind"] in {"enc","diffusion"}:
            case += '    assert result["earlier_logit_change"] > 0\n'
        else:
            case += '    assert result["earlier_logit_change"] < 1e-5\n'
        if c.get("passes"):
            case += f'    assert result["stack_calls"] == {c["passes"]} * result["unique_blocks"]\n'
        if c.get("top"):
            case += f'    assert result["tiny_router"]["top"] == {c["top"]}\n'
        if m["kind"]=="seq":
            case += '    assert result["source_effect"] > 0\n'
        if m["kind"]=="diffusion":
            case += '    assert result["mask_counts"][-1] == 0\n'
    else:
        case += '    assert result["positive_pass"] and result["negative_rejected"]\n'
        if "api" in m:
            case += f'    assert result["dry_run_payload"]["model"] == "{m["api"]}"\n'
    case+='''    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
'''
    return case.replace("from atlas import MODELS\n","")


MULTIMODAL = {parent: case for case, parent in json.loads(
    (ROOT/"multimodal/parent.json").read_text(encoding="utf-8")).items()}


def card(m, no, prev, nxt):
    i, c, k = m["id"], m["config"], m["kind"]
    opener = "結構" if structural(m) else "公開行為"
    mat = (" | ".join([m["mixer"],m["pos"],m["act"]]) if structural(m) else m["mixer"])
    details = facts(m)
    companion = f"　·　[多模態架構與實驗](../multimodal/models/{MULTIMODAL[i]}.md)" if i in MULTIMODAL else ""
    base = f"""[← 全部模型](../README.md)　·　[上一篇]({prev}.md)　·　[下一篇]({nxt}.md)　·　[研究比較](../docs/survey.md){companion}

# {m["name"]}

{no:03}　/　{m["year"]}　/　{m["org"]}　/　**{LABELS[m["status"]]}**

{m["description"]}

{official_section(m)}

[![{m['name']} · {m['feature']}](../diagrams/{i}.svg)](../diagrams/{i}.svg)

## 適合與限制

- **優點**　{m["advantage"]}
- **限制**　{m["limitation"]}

## {opener}與證據

{mat}

"""
    if details:
        base += "| 欄位 | 數值 |\n|---|---:|\n" + "".join(f"| {a} | {b} |\n" for a,b in details) + "\n"
    if structural(m):
        base+="圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。\n"
        if m["status"]=="mirror":
            base+="\n部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。\n"
    else:
        base+="公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。\n"
    base+=f"""
## Python 實驗

{lesson(m)}

```bash
python examples/{i}.py
```

"""
    if structural(m):
        base+=f"[入口及斷言](../examples/{i}.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)\n\n使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。\n"
        if i=="nanbeige-42":
            base+="\n完整深度的[權重共享實驗](../labs/loop_depth.py)會驗證 44 次呼叫、前向等價和反向梯度相加。[推導與結果](../docs/survey.md#loop)\n"
    else:
        base+=f"[入口及斷言](../examples/{i}.py) · [離線檢查與 API 程式](../atlas/interfaces.py)\n\n預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。"
        if m.get("api"):
            base+=f"\n\n另有選用的 `{m['api']}` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。"
        base+="\n"
    extra = remaining_sources(m)
    return base + ("\n## 其他查核來源\n\n" + "".join(
        f"{j}. [{cite(u)}]({u})\n" for j,u in enumerate(extra,1)) if extra else "")


def remaining_sources(m):
    def key(u):
        return u.split("#")[0].rstrip("/").replace("arxiv.org/pdf/", "arxiv.org/abs/")
    seen = {key(item["url"]) for item in links(m)}
    return [u for u in m["sources"] if key(u) not in seen]


def build(check=False, html=None):
    models=list(MODELS.values())
    def put(path,data):
        path=ROOT/path
        if check:
            if not path.is_file() or path.read_text("utf-8")!=data:
                raise RuntimeError("Out of date: "+str(path))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data,encoding="utf-8")
    index=[]
    table=StringIO()
    csvfile=csv.writer(table, lineterminator="\n")
    cols=["year","org","id","name","status","kind","mixer","pos","act","feature","limit_type","api"]
    link_fields = [f"{k}_{f}" for k in ("publication","code","weights") for f in ("type","title","url")]
    csvfile.writerow(cols+list(FIELDS)+["description","advantage","limitation","sources"]+
                     link_fields+["related_urls","reference_note"])
    packed=[]
    old=0
    for no,m in enumerate(models,1):
        i=m["id"]
        svg=Sheet(m,no).draw()
        put(f"diagrams/{i}.svg",svg)
        put(f"examples/{i}.py",example(m))
        put(f"models/{i}.md",card(m,no,models[no-2]["id"],models[no%len(models)]["id"]))
        if html:
            packed.append(dict(**m,svg=svg,practice=lesson(m),facts=facts(m),label=LABELS[m["status"]],no=no,
                               extra=[dict(url=u,title=cite(u)) for u in remaining_sources(m)]))
        cfg=m["config"]
        info=m["official"]
        pub,code=info["publication"],info["code"]
        refs = [info.get(k,{}).get(f,"") for k in ("publication","code","weights") for f in ("type","title","url")]
        csvfile.writerow([m.get(f,"") for f in cols]+[cfg.get(f,"") for f in FIELDS]+
                         [m["description"],m["advantage"],m["limitation"]," ".join(m["sources"])]+refs+
                         [" ".join(x["url"] for x in info.get("more", [])),info.get("note","")])
        if m["year"]!=old:
            old=m["year"]
            index.append(f"\n## {old}\n\n| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |\n|---|---|---:|---:|---:|---|---|\n")
        topic=m["mixer"] if structural(m) else "◌ "+m["feature"]
        index.append(f"| [{m['name']}](models/{i}.md) | {topic} | {depth(m)} | {heads(m)} | {routed(m)} | {anchor(pub,'文獻')} · {anchor(code,'SDK' if code['type']=='Python SDK' else '程式')} | [圖](diagrams/{i}.svg) · [示範](examples/{i}.py) |\n")
    put("docs/official.md",official_index(models))
    put("data/comparison.csv",table.getvalue())
    put("README.md",(ROOT/"docs/intro.md.in").read_text("utf-8").rstrip()+"\n"+"".join(index))
    if html:
        tpl=(ROOT/"tools/reader.html.in").read_text("utf-8")
        payload=json.dumps(packed,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
        dest=Path(html)
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_text(tpl.replace("__ATLAS_DATA__",payload),encoding="utf-8")
    print(f"{len(models)} cards · {len(models)} diagrams · {len(models)} Python entry points")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--check",action="store_true")
    ap.add_argument("--html", help="Generate a portable local reader at this path")
    args=ap.parse_args()
    build(args.check,args.html)
