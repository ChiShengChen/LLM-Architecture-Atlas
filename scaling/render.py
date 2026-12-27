"""Offline rendering of the scaling report. Only the Python standard library is required."""
import argparse
import json
import math
from html import escape
from .fit import ROOT, report, read
from .protocol import SIZES, P_STEPS, WIDTHS, STEPS, parameters


def chart(data):
    out = ['<svg viewBox="0 0 1160 842" width="1160" height="842" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc">',
           '<title id="title">When does a larger model help?</title>',
           '<desc id="desc">Two heat maps. Rows show model size. Columns show time in training. The final row and column are held out for extrapolation. A lower number indicates lower loss within a panel.</desc>',
           '<rect width="1160" height="842" rx="14" fill="#f7f9f7"/><g font-family="Arial, Helvetica, sans-serif">']
    def t(x,y,value,sz=19,bold=False,anchor="start",color="#12303d"):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{sz}" '
                   f'font-weight="{700 if bold else 400}">{escape(str(value))}</text>')
    t(44,43,"ATLAS    /    09     +     SCALING",17,True,color="#00695c")
    t(44,94,"When does a larger model help?",39,True)
    t(44,127,"Read each panel separately. Darker cells mean lower loss.",20)
    out.append('<rect x="846" y="104" width="29" height="24" fill="none" stroke="#ab4316" stroke-width="3" stroke-dasharray="6 4"/>')
    t(888,124,"Held out of fit",19,True,color="#923c17")
    for key,title,top,labels,heads in [
        ("byte","01    WikiText-2    /    validation NLL per byte    /    four initializations",182,
         [f"{parameters(d):,}" for d in WIDTHS],[f"{s:,}" for s in STEPS]),
        ("pythia","02    Pythia    /    log LAMBADA perplexity    /    official zero-shot logs",494,
         [s.upper() for s in SIZES],[f"{s//1000}k" for s in P_STEPS])]:
        p=data[key]["points"]
        t(44,top,title,23,True)
        t(44,top+33,"Parameters",16,True)
        t(1110,top+33,"step",16,True,"end")
        x0,y0,w,h=204,top+44,137,39
        for col,s in enumerate(heads):
            t(x0+col*w+w/2,top+33,s,17,True,"middle")
        lo,hi=min(a["actual"] for a in p), max(a["actual"] for a in p)
        for i,name in enumerate(labels):
            t(46,y0+i*h+26,name,19,True)
            for j in range(len(heads)):
                a=p[i*len(heads)+j]["actual"]
                frac=(math.log(a)-math.log(lo))/(math.log(hi)-math.log(lo))
                rgb=tuple(round(x+(y-x)*frac) for x,y in zip((6,77,74),(225,241,231)))
                x,y=x0+w*j,y0+h*i
                out.append(f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="5" fill="rgb{rgb}"/>')
                t(x+w/2,y+26,f"{a:.3f}",18,False,"middle", "#ffffff" if frac <.46 else "#0b202c")
        r=y0+(len(labels)-1)*h
        out.append(f'<path d="M{x0+w*5} {y0-1}H{x0+w*6+1}V{r+h+1}H{x0-1}V{r}H{x0+w*5}Z" fill="none" '
                   'stroke="#ab4316" stroke-width="3" stroke-dasharray="7 4"/>')
    out += ['</g>','</svg>']
    return "\n".join(out)+"\n"


def tables(data):
    lines=["# 實測表與外推誤差", "", "[研究設計](README.md) · [逐格預測與誤差](analysis.json) · "
           "[CPU 訓練曲線](byte.json) · [等算力重跑](matched.json) · [官方紀錄摘錄](pythia.json)", "",
           "![兩個模型尺寸和訓練步數熱圖，虛線是未納入擬合的資料](grid.svg)", "",
           "## 每個尺寸的最終獨立測試", "",
           "每次只在第 2,048 步計算測試損失。標準差跨四個初始值，並未重抽文本。", "",
           "| 寬度 | 參數 | 測試 NLL，nat/byte | 種子標準差 | bits/byte |",
           "|---:|---:|---:|---:|---:|"]
    for row in data["byte"]["test"]:
        lines.append('| {width} | {n:,} | {mean:.5f} | {sd:.5f} | {bits_per_byte:.5f} |'.format(**row))
    lines += ["", "## 外推與基準", "", "本庫用驗證 NLL，官方紀錄用 ln PPL。每列誤差為該矩形之外各點的平均絕對誤差。"
              "各點等權，不同資料集的量尺不可相加。", "",
              "| 來源 | 留出 | 點數 | 冪律 | 沿用邊界 |", "|---|---|---:|---:|---:|"]
    for name,key in [("CPU","byte"),("Pythia","pythia")]:
        res=data[key]
        for k,txt in [("width","最大模型"),("duration","最長訓練"),("both","兩者交點"),("all","合計")]:
            r=res["metrics"][k]
            lines.append(f'| {name} | {txt} | {r["count"]} | {r["prediction"]:.5f} | {r["carry"]:.5f} |')
    lines += ["", "### 擬合係數及事後敏感度分析", "",
              "| 資料 | α | β | 留出點 | 冪律 MAE | 沿用邊界 MAE |", "|---|---:|---:|---:|---:|---:|"]
    for name,res in [("CPU 四種子均值",data["byte"]),("Pythia 全時段",data["pythia"]),
                     *[(f"Pythia 自 {int(start):,} 步起",trial) for start,trial in data["late"].items()]]:
        f,m=res["fit"],res["metrics"]["all"]
        lines.append(f'| {name} | {f["alpha"]:.4f} | {f["beta"]:.4f} | {m["count"]} | '
                     f'{m["prediction"]:.5f} | {m["carry"]:.5f} |')
    lines += ["", "各起點使用剩餘時段重新擬合，留出點集合也跟著縮減。"
              "本庫四個種子各自擬合所得的 α、β 範圍為 " + "、".join(
                  f"{min(v):.4f}–{max(v):.4f}" for v in [[q[k] for q in data['byte']['fits_per_seed'].values()]
                                                    for k in ['alpha','beta']])+"。", "",
              "## 相近計算量下的比較", "",
              "每格列出實際訓練步數與平均驗證 NLL，粗體只標示該列最低的均值。"
              "預算以十億次浮點運算為單位。兩種估計都略去逐元素操作。", "",
              "| 估法 | 預算 | "+" | ".join(f"d={w}" for w in WIDTHS)+" |",
              "|---|---:|"+"---:|"*len(WIDTHS)]
    rows=data["compute"]["rows"]
    for method,budget in dict.fromkeys((r['method'],r['budget']) for r in rows):
        picks=[r for r in rows if (r["method"],r["budget"])==(method,budget)]
        cells=[]
        for p in picks:
            s=f'{p["step"]} / {p["mean"]:.4f}'
            cells.append(f'**{s}**' if p["mean"]==min(r["mean"] for r in picks) else s)
        lines.append(f'| {method} | {budget/1e9:.2f} | '+" | ".join(cells)+" |")
    lines+=["",f'最偏離目標的一格為 {data["compute"]["max_gap"]:.2%}。'
                f'與主訓練重合的 {data["compute"]["overlap"]} 次驗證損失逐一比對相同。'
                "這組重跑沿用相同種子，不能當成額外的獨立種子。", "",
            "## 官方零樣本困惑度", "",
            "每格連回原始 JSON。取 lambada_openai 的 ppl，未使用本庫的 WikiText-2 評測。", "",
            "| Pythia | "+" | ".join(f"{s:,} 步" for s in P_STEPS)+" |", "|---|"+"---:|"*len(P_STEPS)]
    sources=read("inputs")
    for m in SIZES:
        cells=[f'[{x["ppl"]:.3f}]({sources[x["file"]]["url"]})' for x in read("pythia")["rows"] if x["size"]==m]
        lines.append("| "+m.upper()+" | "+" | ".join(cells)+" |")
    return "\n".join(lines)+"\n"


def files():
    result = report()
    yield ROOT/"analysis.json", json.dumps(result, indent=2,allow_nan=False)+"\n"
    yield ROOT/"tables.md", tables(result)
    yield ROOT/"grid.svg", chart(result)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true")
    args=p.parse_args()
    for path,content in files():
        if args.check:
            if path.read_text()!=content:
                raise SystemExit(f"Stale file {path.name}")
        else:
            path.write_text(content)
