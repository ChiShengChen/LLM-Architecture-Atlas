"""Render tables from saved metrics, without external datasets or optional dependencies."""
import argparse
import json
from pathlib import Path
from math import ceil, floor
from random import Random
from statistics import mean

ROOT = Path(__file__).parent
NAMES = {"last": "最後值", "season": "前一日", "ttm": "TTM",
         "bolt_tiny": "Bolt Tiny", "bolt_mini": "Bolt Mini"}


def read(directory, key):
    path = Path(directory) / (key+".json")
    record = json.loads(path.read_text(encoding="utf8"))
    if record["experiment"] != key:
        raise ValueError(path)
    return record["results"]


def interval(triple, digits=3, factor=1):
    return "{} [{}，{}]".format(*(f"{x*factor:.{digits}f}" for x in triple))


def blocks(errors, length, draws=5000):
    """Circular moving-block bootstrap for a paired series of origin losses."""
    n = len(errors)
    if not 1 <= length <= n:
        raise ValueError(length)
    rng = Random(2026)
    def means(w):
        return [sum((errors+errors)[i:i+w]) for i in range(n)]
    full, left = divmod(n, length)
    v, tail = means(length), means(left)
    out = sorted((sum(rng.choices(v, k=full))+rng.choice(tail))/n for _ in range(draws))
    return mean(errors), out[floor(.025*draws)], out[ceil(.975*draws)-1]


def tables(directory):
    lines = ["# 實測數字與配對差異", "",
             "[如何重跑和判讀](README.md) · [產生表格的程式](tables.py)", "",
             "方括號是 95% 重抽樣區間。各欄僅在同一組輸入與協定內比較。", "",
             "## 語言", "", "同一批 4,096 個續文詞元。PPL 越低越好。最後兩欄為平均每詞元負對數概似的差值，單位為 nat。", "",
             "| Pythia | 前文 32 | 前文 256 | 錯配 256 | 短減長 | 錯配減長 |",
             "|---|---:|---:|---:|---:|---:|"]
    lang = read(directory, "language")
    for k, m in lang["models"].items():
        p = m["ppl"]
        lines.append(f'| {k} | {p["ctx32"]:.2f} | {p["ctx256"]:.2f} | {p["swapped256"]:.2f} | '
                     f'{interval(m["short_minus_long"])} | {interval(m["swapped_minus_long"])} |')
    v = read(directory, "vision")
    lines.extend(["", "## 圖文", "", "TinyCLIP 每類 100 張。每列為真實標記，括號內為常見誤判張數。", "",
                  "| 類別 | 完整提示答對 | 僅類名答對 | 完整提示最常混淆為 |", "|---|---:|---:|---|"])
    for i, name in enumerate(v["classes"]):
        row = v["metrics"]["original"]["confusion"][i]
        plain = v["metrics"]["names_only"]["confusion"][i]
        top = max((j for j in range(len(row)) if j != i), key=row.__getitem__)
        lines.append(f'| {name} | {row[i]} | {plain[i]} | {v["classes"][top]}（{row[top]}） |')
    lines.extend(["", '<a id="forecast-table"></a>', "", "## 時間序列", "",
                  "目標為 OT，單位沿用原始檔。每行按 MAE 比較。粗體為同列最低值，未以多重比較校正，不能據此認定勝出。", "",
                  "| 資料 | 步數 | 起點 | 最後值 | 前一日 | TTM | Bolt Tiny | Bolt Mini |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|"])
    forecast = read(directory, "forecast")
    pairs = []
    probs = []
    for trace in forecast["origin_mae"]:
        db, h = trace["dataset"], trace["horizon"]
        rows = {r["model"]: r for r in forecast["rows"] if (r["dataset"], r["horizon"]) == (db, h)}
        a = trace["abs_errors"]
        values = [rows[m]["mae"] for m in NAMES]
        cells = [f"**{v:.4f}**" if v == min(values) else f"{v:.4f}" for v in values]
        lines.append(f'| {db} | {h} | {len(a["last"])} | '+" | ".join(cells)+" |")
        width = ceil(7*(24 if db[3] == "h" else 96)/h)
        diff = [interval(blocks([x-y for x, y in zip(a[name], a["last"], strict=True)], width), 4)
                for name in ["ttm", "bolt_tiny", "bolt_mini"]]
        pairs.append(f'| {db} | {h} | {width} | '+" | ".join(diff)+" |")
        for name in ["bolt_tiny", "bolt_mini"]:
            r = rows[name]
            probs.append(f'| {db} | {h} | {NAMES[name]} | {r["coverage80"]:.1%} | '
                         f'{r["width80"]:.3f} | {r["pinball_3"]:.3f} | {r["crossings"]:.2%} |')
    lines.extend(["", "### 相對最後值的配對 MAE 差", "",
                  "負值代表誤差較小。用各起點保留到小數第六位的誤差做環形移動區塊 bootstrap，每塊約一週，向上取整為完整起點。"
                  "每次抽滿同樣多起點，尾塊截短。5,000 次，種子 2026。週期、相鄰依賴與分布漂移會影響區間。", "",
                  "| 資料 | 步數 | 每塊起點 | TTM | Bolt Tiny | Bolt Mini |",
                  "|---|---:|---:|---:|---:|---:|", *pairs,
                  "", "### 名目 80% 區間", "",
                  "比較第 10 到第 90 百分位。Pinball 為 0.1、0.5、0.9 三點等權平均損失，交叉率指分位數次序錯誤的比例。", "",
                  "| 資料 | 步數 | 模型 | 實際涵蓋 | 平均寬度 | Pinball | 交叉率 |",
                  "|---|---:|---|---:|---:|---:|---:|", *probs,
                  "", "## ECG", "",
                  "PTB-XL 第 10 折的 120 人。每個標籤獨立擬合，macro 為不加權平均。AP 採排名的 average precision。Brier 越低越好。", "",
                  "| 標籤 | 測試陽性 | AUROC | AP | Brier | BA | 表示 |",
                  "|---|---:|---:|---:|---:|---:|---|"])
    ecg = read(directory, "ecg")
    for label in ecg["descriptor"]:
        for rep, name in [("descriptor", "波形統計"), ("hubert", "凍結 HuBERT-ECG")]:
            r = ecg[rep][label]
            count = r["positives"][2] if "positives" in r else "—"
            lines.append(f'| {label} | {count} | {r["auroc"]:.4f} | {r["ap"]:.4f} | '
                         f'{r["brier"]:.4f} | {r["ba"]:.4f} | {name} |')
    delta = ecg["hubert"]["macro"]["auroc"]-ecg["descriptor"]["macro"]["auroc"]
    lines.extend(["", f'凍結表示減波形統計的 macro AUROC 為 {interval([delta, *ecg["macro_auc_paired_ci"]], 4)}。'
                  f'有效重抽樣 {ecg["valid_draws"]:,} 次。', "",
                  "## CPU 時間", "",
                  "批次 1，每項暖機後 20 次，單位 ms。共享 CPU 有其他程序同時運行。這些數字適合確認計時邊界，不能據此排部署速度。", "",
                  "| 模型 | 一次測量的操作 | p50 | p95 |", "|---|---|---:|---:|"])
    def timing(name, op, t):
        lines.append(f'| {name} | {op} | {t["ms_p50"]:.2f} | {t["ms_p95"]:.2f} |')
    for k, m in lang["models"].items():
        for c, t in m["batch1"].items():
            timing("Pythia "+k, "預填 "+c, t["prefill"])
            timing("Pythia "+k, f"前文 {c}，16 步平均每 token",
                   {f"ms_{p}": t["decode_ms_per_token_"+p] for p in ("p50", "p95")})
    timing("TinyCLIP", "單張圖片編碼", v["image_encoder_ms"])
    for k, t in forecast["batch1_48"].items():
        timing(NAMES[k], "512 → 96，保留前 48" if k=="ttm" else "512 → 48", t)
    timing("HuBERT-ECG", "單一五秒窗編碼", ecg["encoder_ms_5s"])
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path, default=ROOT/"results", nargs="?")
    print(tables(p.parse_args().directory), end="")
