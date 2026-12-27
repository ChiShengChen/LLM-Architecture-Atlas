"""Create EEG report and vector figure directly from published aggregate data."""
import argparse
from pathlib import Path
from html import escape
from .tables import ROOT, read, interval

NAMES = {"power": "頻帶功率", "spd": "對數共變異數", "csp_lda": "雙頻帶 CSP + LDA",
         "mdm": "對數歐氏 MDM", "tangent": "白化切空間", "cbramod": "CBraMod",
         "ttm": "TTM R2", "eegpt": "EEGPT"}
CURVES = [("power", "Power", "#9a5101"), ("spd", "Log covariance", "#005844"),
          ("cbramod", "CBraMod", "#3452bf"), ("ttm", "TTM R2", "#9e3981"),
          ("eegpt", "EEGPT", "#2e7191")]


def label(db, k):
    return NAMES[k] + (" †" if k == "eegpt" and db == "physio" else "")


def render(data, net):
    lines = ["# 腦波實測全表", "", "[實驗協定](eeg.md) · [數值 JSON](results/eeg.json) · "
             "[EEGNet JSON](results/eegnet.json) · [表格程式](eeg_tables.py)", "",
             "主指標為每人先算平衡準確率（BA），再對人等權平均。方括號是以人為單位的 95% bootstrap 區間，"
             "下表皆以百分比表示。差值以百分點表示。† 標明 EEGPT 預訓練已含 PhysioMI 來源，"
             "含該目標的分數不能當作未見來源泛化。", ""]
    for db, heading, last in [("bnci", "BCI IV-2a，四分類，9 人", 32),
                              ("physio", "PhysioMI，二分類，32 人", 30)]:
        lines.extend(["## "+heading, "", "同一測試集，分別用其他受試者早期資料或自己的早期資料訓練。", "",
                      "| 方法 | 跨人，未校正 | 本人前段訓練 | 跨人相對對數共變異數 | 本人相對對數共變異數 |",
                      "|---|---:|---:|---:|---:|"])
        for key in NAMES:
            m = data[db][key]
            cells = [interval(m[c][metric], 2, 100) for metric in ["ba_ci", "vs_spd"]
                     for c in ["zero", "within"]]
            lines.append("| "+label(db, key)+" | "+" | ".join(cells)+" |")
        lines.append("| EEGNet 小型版 | — | "+interval(net[db]["within"]["ba_ci"], 2, 100)+" | — | — |")
        lines.extend(["", "### 每人總校正試次", "", "每人每個預算抽三次，再對人平均。這些欄位保留跨人基礎模型，"
                      "不等同於只用本人資料重新訓練。", "",
                      f"| 特徵 | 0 | 1 | 4 | 8 | 16 | {last} |", "|---|---:|---:|---:|---:|---:|---:|"])
        for key, _, _ in CURVES:
            m = data[db][key]
            values = [m[name]["ba_ci"][0]*100 for name in ["zero", "k1", "k4", "k8", "k16", f"k{last}"]]
            lines.append("| "+label(db, key)+" | "+" | ".join(f"{x:.2f}" for x in values)+" |")
        lines.extend(["", "### 其他指標", "", "每格依序是一般準確率（%）、Cohen κ、macro F1。後兩者以原尺度顯示。", "",
                      "| 方法 | 跨人，未校正 | 本人前段訓練 |", "|---|---:|---:|"])
        for key in NAMES:
            cells = []
            for c in ["zero", "within"]:
                met = data[db][key][c]["mean_metrics"]
                cells.append(f'{met["accuracy"]*100:.2f} / {met["kappa"]:.3f} / {met["macro_f1"]:.3f}')
            lines.append("| "+label(db, key)+" | "+" | ".join(cells)+" |")
        lines.append("")
    lines.extend(["## 跨資料集", "",
                  "兩邊都只保留左右手。各用來源資料的早期試次訓練，目標資料的最後一段測試。這是兩個不同目標，不能將四分類成績直接放進來。"
                  " † 右欄測試來源與 EEGPT 預訓練重疊。反向遷移的訓練來源也與其預訓練重疊。", "",
                  "| 特徵 | PhysioMI → IV-2a | IV-2a → PhysioMI |", "|---|---:|---:|"])
    for key, name in NAMES.items():
        cells = [interval(data[db][key]["from_other"]["ba_ci"], 2, 100) for db in ("bnci", "physio")]
        lines.append(f'| {name} | {cells[0]} | {cells[1]}{" †" if key=="eegpt" else ""} |')
    return "\n".join(lines)+"\n"


def figure(data):
    """Two-panel calibration paths with categorical budgets, in labelled percent units."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="838" viewBox="0 0 1060 838" role="img">',
           '<title>EEG calibration on held-out subjects</title>',
           '<desc>Mean balanced accuracy against the number of labelled motor imagery trials. '
           'Each panel has its own vertical range. EEGPT has pretraining overlap on PhysioMI.</desc>',
           '<rect width="1060" height="838" fill="#fff"/>',
           '<g font-family="Arial, Helvetica, sans-serif" fill="#142d37">']
    def txt(x, y, s, size=18, weight=400, anchor="start", color="#142d37"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                   f'text-anchor="{anchor}" fill="{color}">{escape(s)}</text>')
    txt(48, 45, "Label budget and motor imagery decoding", 32, 700)
    txt(48, 78, "Subject-mean balanced accuracy (%)    /    3 calibration draws    /    Equal spacing by budget", 19)
    for (key, name, color), x in zip(CURVES, [53, 188, 439, 621, 788]):
        out.append(f'<path d="M{x},116 h29" stroke="{color}" stroke-width="4"/>')
        txt(x+38, 122, name, 19, 700, color=color)
    for db, top, last, title, low, high in [
        ("bnci", 189, 32, "BCI IV-2a    /    Four classes    /    9 people    /    Next session", 25, 55),
        ("physio", 507, 30, "PhysioMI    /    Two classes    /    32 people    /    Next run", 45, 75)]:
        budgets = [0, 1, 4, 8, 16, last]
        def pos(i, val):
            return 105 + i*164, top+214-(val-low)/(high-low)*214
        txt(48, top-24, title, 21, 700)
        for level in range(low, high+1, 5):
            _, y = pos(0, level)
            out.append(f'<path d="M105,{y} H925" stroke="#d2dfdf" stroke-width="1.5"/>')
            txt(85, y+6, str(level), 18, anchor="end")
        for i, b in enumerate(budgets):
            txt(pos(i, 0)[0], top+243, str(b), 18, 600, "middle")
        endpoints = []
        for j, (key, name, color) in enumerate(CURVES):
            m = data[db][key]
            values = [100*m["zero" if b == 0 else f"k{b}"]["ba_ci"][0] for b in budgets]
            if not all(low <= v <= high for v in values):
                raise ValueError("Update figure domain before publishing")
            points = [pos(i, v) for i, v in enumerate(values)]
            coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
            dash = ['none','none','8 4','4 4','12 4 2 4'][j]
            out.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="3.6" '
                       f'stroke-dasharray="{dash}" fill="none"/>')
            for x, y in points:
                out.append(f'<circle cx="{x}" cy="{y:.1f}" r="5" fill="{color}" stroke="#fff" stroke-width="1.2"/>')
            endpoints.append((points[-1][1], color, values[-1]))
        last_y = top-10
        for y, color, value in sorted(endpoints):
            at = max(y, last_y+21)
            out.append(f'<path d="M931,{y:.1f} L956,{at:.1f}" stroke="{color}" stroke-width="1.4"/>')
            txt(966, round(at+6), f"{value:.1f}", 18, 600, color=color)
            last_y = at
    txt(48, 795, "Each step uses a different number of labelled trials per person. Test trials stay fixed.", 18, 600)
    txt(48, 823, "EEGPT pretraining includes PhysioMI. See paired intervals and subject counts in the tables.", 17, 400)
    return "\n".join(out+["</g>", "</svg>"])+"\n"


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("directory", nargs="?", type=Path, default=ROOT/"results")
    arg.add_argument("--svg", action="store_true")
    a = arg.parse_args()
    values = read(a.directory, "eeg")
    print(figure(values) if a.svg else render(values, read(a.directory, "eegnet")), end="")
