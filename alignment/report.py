"""Render paired, task-specific measurements from aggregate statistics."""
import argparse
from pathlib import Path
import json

HERE = Path(__file__).parent
ARMS = ("a","b","joint","wrong_b")
NAMES = {"image":"TinyCLIP", "eeg":"IV-2a", "ecg":"PTB-XL",
         **{k:k for k in ("ETTh1","ETTh2","ETTm1","ETTm2")}}


def read(folder=HERE/"results"):
    rows = {}
    for key in ("image","eeg","ecg","ett","sensitivity"):
        payload = json.loads((folder/f"{key}.json").read_text())
        if set(payload["rows"]) != (set(list(NAMES)[3:]) if key in ("ett","sensitivity") else {key}):
            raise ValueError(key)
        for name, r in payload["rows"].items():
            for arm, field in (("a","a_minus_joint"), ("b","b_minus_joint"), ("wrong_b","wrong_minus_joint")):
                if abs(r["loss"][arm]-r["loss"]["joint"]-r[field][0]) > 1e-10:
                    raise ValueError(f"{key} {arm} mismatch")
            rows[("val-" if key == "sensitivity" else "")+name] = r
    return rows


def render(rows):
    lines = ["# 加入第二組資訊的實際影響", "", "[設計、圖與推導](README.md) · [彙總檔](results/) · "
             "[分析程式](study.py) · [事後敏感度分析](sensitivity.py)", "",
             "各列測試樣本固定。多類 Brier 對類別加總，多標籤 Brier 對標籤平均。"
             "MSE 依各資料的原始尺度。主指標越低越好。", "",
             "## 主指標", "", "| 任務 | 單位數 | 損失 | A | B | A+B | 錯配 B |",
             "|---|---:|---|---:|---:|---:|---:|"]
    def values(key, score, fmt):
        return " | ".join(format(rows[key][score][a],fmt) for a in ARMS)
    def interval(x):
        return f"{x[0]:+.4f} [{x[1]:+.4f}, {x[2]:+.4f}]"
    for k, name in NAMES.items():
        kind = "MSE" if k.startswith("ETT") else "Brier"
        lines.append(f'| {name} | {rows[k]["units"]} | {kind} | {values(k,"loss",".4f")} |')
    lines += ["", "## 配對差異", "", "正值表示 A+B 的損失較低。中括號是 5,000 次重抽的 95% 區間，"
              "最右欄反映破壞配對的代價。這些區間固定訓練過程，未校正多重比較。", "",
              "| 任務 | A 減融合 | B 減融合 | 錯配減融合 |","|---|---:|---:|---:|"]
    for k, name in NAMES.items():
        cells = [interval(rows[k][f+"_minus_joint"]) for f in ["a","b","wrong"]]
        lines.append(f'| {name} | '+" | ".join(cells)+" |")
    lines += ["", "## 第二指標", "", "PTB-XL 的機率 MAE 對五個二元標記等權平均。", "",
              "| 任務 | 指標 | A | B | A+B | 錯配 B |", "|---|---|---:|---:|---:|"]
    for k,name in NAMES.items():
        is_acc = k in ("image","eeg")
        kind = "準確率 ↑" if is_acc else ("機率 MAE ↓" if k=="ecg" else "MAE ↓")
        lines.append(f'| {name} | {kind} | {values(k,"secondary",".2%" if is_acc else ".4f")} |')
    lines += ["", "## ETT 事後敏感度分析", "",
              "每個輸入組合各自依中間四個月驗證 MSE 挑選 Ridge 係數。保留測試區間和原始訓練列。"
              "完整格點在 [JSON](results/sensitivity.json)。", "",
              "| 資料 | 係數 A / B / A+B | A MSE | A+B MSE | A 減融合與區間 |","|---|---|---:|---:|---:|"]
    for k in list(NAMES)[3:]:
        r=rows["val-"+k]
        alpha=" / ".join(str(v["alpha"]) for v in r["choice"])
        lines.append(f'| {k} | {alpha} | {r["loss"]["a"]:.4f} | {r["loss"]["joint"]:.4f} | '
                     f'{interval(r["a_minus_joint"])} |')
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path, nargs="?", default=HERE/"results")
    print(render(read(p.parse_args().folder)), end="")
