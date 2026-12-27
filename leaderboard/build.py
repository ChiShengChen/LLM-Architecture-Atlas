"""Validate public results, keep different protocols apart and publish deterministic assets."""
import argparse
import csv
from hashlib import sha256
import io
import json
import math
import re
import sys
from .catalog import catalog, HERE, ROOT, URL, EXTERNAL, LOCAL

EXPOSURE = {"na":"不適用","unknown":"未排除","overlap":"來源重疊"}
SNAPSHOT = "2026-12-28"
EXACT = "解析基準"


def file_hash(rel):
    p=ROOT/rel
    if not p.is_file() or not p.resolve().is_relative_to(ROOT) or ".." in rel.split("/"):
        raise ValueError(f"Invalid source {rel}")
    return sha256(p.read_bytes()).hexdigest()


def number(v):
    return type(v) in (float,int) and math.isfinite(v)


def rank(b):
    """No grand score. Treat exact numeric ties equally, preserving full precision."""
    if not re.fullmatch("[a-z0-9-]+",b["id"]) or type(b["revision"]) is not int or b["revision"]<1:
        raise ValueError("Invalid protocol identifier")
    if b["direction"] not in ("min","max") or not b["protocol"].strip() or not b["metric"].strip():
        raise ValueError("Missing comparison direction or protocol")
    if len(b["rows"])<2:
        raise ValueError("A table requires two alternatives")
    labels=set()
    pools=set()
    for row in b["rows"]:
        v=row["value"]
        name=row["model"]
        if not name.strip() or name in labels:
            raise ValueError("Duplicate or blank method")
        labels.add(name)
        if row["evidence"] not in {LOCAL,EXTERNAL,EXACT} or row["exposure"] not in EXPOSURE:
            raise ValueError("Unknown evidence or exposure")
        if row["evidence"]!=EXACT:
            pools.add(row["evidence"])
        if (not number(v) or v<0 or ((b["percent"] or b["metric"]=="AUROC") and v>1)
            or (b["metric"]=="PPL" and v<1)):
            raise ValueError("Invalid metric")
        rng=row["interval"]
        if rng is not None:
            if (not b["interval_label"] or len(rng)!=2 or not all(map(number,rng)) or rng[0]>rng[1]
                or rng[0]<0 or (b["percent"] and rng[1]>1)):
                raise ValueError("Invalid sampling interval")
        if row["exposure"]=="overlap" and not row["note"]:
            raise ValueError("Missing overlap note")
    if len(pools)!=1:
        raise ValueError("Cannot pool published and locally evaluated checkpoints")
    ordered=sorted(b["rows"],key=lambda row:row["value"],reverse=b["direction"]=="max")
    out=[]
    for i,row in enumerate(ordered):
        pos=out[-1]["rank"] if i and ordered[i-1]["value"]==row["value"] else i+1
        out.append({**row,"rank":pos})
    return {**b,"rows":out}


def freeze(items):
    boards=[rank(b) for b in items]
    if len({b['id'] for b in boards})!=len(boards):
        raise ValueError("Duplicate protocol")
    files={r['source'] for b in boards for r in b['rows']}
    files.update(b["doc"] for b in boards)
    files.update({"scaling/byte.json", "scaling/inputs.json", "bench/manifest.json"})
    for b in boards:
        for s in [b["title"],b["category"],b["protocol"],b["unit"],b["metric"],b["interval_label"],
                  *(v for r in b["rows"] for v in [r["model"],r["note"],r["source"]])]:
            if not isinstance(s,str) or re.search(r"[|<>\r\n]",s) or s.lstrip().startswith(("=","+","@","-")):
                raise ValueError(f"Unpublishable label {s!r}")
    return dict(schema=1, date=SNAPSHOT, count=sum(len(b["rows"]) for b in boards),
                sources={f:file_hash(f) for f in sorted(files)}, boards=boards)


def fmt(b, v):
    return format(v,"."+str(b["digits"])+("%" if b["percent"] else "f"))


def ranges(b, row):
    pair=row["interval"]
    return "–" if not pair else "–".join(fmt(b,v) for v in pair)


def csv_table(data):
    s=io.StringIO()
    w=csv.writer(s,lineterminator="\n")
    w.writerow("snapshot id revision category title protocol metric direction unit rank method value interval_low interval_high interval_label evidence overlap note source sha256".split())
    for b in data["boards"]:
        for r in b["rows"]:
            w.writerow([data["date"],*(b[k] for k in ("id","revision","category","title","protocol",
                          "metric","direction","unit")),r["rank"],r["model"],r["value"],*(r["interval"] or ["",""]),
                        b["interval_label"],r["evidence"],r["exposure"],r["note"],r["source"],data["sources"][r["source"]]])
    return s.getvalue()


def markdown(data):
    boards=data["boards"]
    lines=["# 公開排行榜　/　Foundation Model Atlas", "",
           "[回主圖鑑](../README.md) · [互動版 HTML 下載](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/leaderboard/Atlas-Rank.html) · "
           "[CSV](scores.csv) · [JSON 與來源摘要](scores.json) · [如何新增、查核與更新](CONTRIBUTING.md)","",
           f'**{data["date"]}**　共 {len(boards)} 組可比較的設定、{data["count"]} 筆成績。'
           "每一組各自排名。同一方法能在不同資料、步數或預算下出現多次。", "",
           "**先看這三組。** [IV-2a 無個人標記](#bnci-zero) → [加入 32 筆標記](#bnci-k32) → "
           "[只用本人資料](#bnci-within)。同一測試組，三種可用的訓練資訊。", "",
           "**另一個會改變排名的條件是算力。** [固定資料量](#byte-end)和[固定估計訓練量](#compute-6nd-375675420672)用不同切分展示。"
           "若要比較同一驗證集上的排名，請看[熱圖與同預算實驗](../scaling/tables.md)。","",
           "## 讀表方式","",
           "- ↓ 越低越好，↑ 越高越好。名次使用未四捨五入的數值，完全同分並列。差異小時請點協定查配對分析。名次不代表統計顯著。",
           "- 來源重疊表示已知預訓練資料來源相同。未排除表示缺乏逐筆比對。不適用表示方法不使用預訓練權重。[證據與限制](../bench/sources.md)。",
           "- 各列附原始彙總檔。未估計個別區間時省略該欄。種子標準差、作者標準誤及配對差不當作單一分數的區間。臨床相關結果僅供研究。",
           "- 本庫測量、解析期望和作者公開評測以來源欄區分。錯配、人工標籤等壓力測試見[失敗案例](../bench/failures.md)及[視角實驗](../alignment/tables.md)。",
           "", "## 依使用條件選表", ""]
    for cat in dict.fromkeys(b["category"] for b in boards):
        lines += ["**"+cat+"**　"+" · ".join(f'[{b["title"]}](#{b["id"]})' for b in boards if b["category"]==cat),""]
    for b in boards:
        arrow="↓" if b["direction"]=="min" else "↑"
        lines += [f'<a id="{b["id"]}"></a>', "",f'### {b["title"]}',"",
                  f'{b["protocol"]} [協定與限制](../{b["doc"]}) · {b["unit"]} · v{b["revision"]}',""]
        if b["interval_label"]:
            lines += [b["interval_label"]+"。",""]
        cols=" 區間 |" if b["interval_label"] else ""
        lines += [f'| 名次 | 方法 | {b["metric"]} {arrow} |{cols} 證據 | 預訓練交集 |',
                  '|---:|---|---:|'+('---:|' if cols else '')+'---|---|']
        for r in b["rows"]:
            ci=f' {ranges(b,r)} |' if cols else ""
            lines.append(f'| {r["rank"]} | {r["model"]} | {fmt(b,r["value"])} |{ci} '
                         f'[{r["evidence"]}](../{r["source"]}) | {EXPOSURE[r["exposure"]]} |')
        lines.append("")
        lines.extend(f'- {r["model"]}　{r["note"]}' for r in b["rows"] if r["note"])
        lines+=["","[回到索引](#依使用條件選表)",""]
    return "\n".join(lines)


def outputs():
    data=freeze(catalog())
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False)
    yield HERE/"scores.json",json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n"
    yield HERE/"scores.csv",csv_table(data)
    yield HERE/"README.md",markdown(data)
    template=(HERE/"template.html").read_text()
    yield HERE/"Atlas-Rank.html",template.replace("@@DATA@@",payload.replace("<",r"\u003c")).replace("@@URL@@",URL)


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    errors=[]
    for path,rendered in outputs():
        if args.check:
            if not path.is_file() or path.read_text()!=rendered:
                errors.append(path.name)
        else:
            path.write_text(rendered)
    if errors:
        sys.exit("Rebuild with python -m leaderboard.build: "+", ".join(errors))
    print("Verified leaderboard" if args.check else "Rebuilt leaderboard")
