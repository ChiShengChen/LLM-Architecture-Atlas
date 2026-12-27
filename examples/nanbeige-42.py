"""Run from any directory. Nanbeige 4.2 · 3B / 22 distinct layers · 44 visits.
用兩個不同區塊跑兩遍，每遍完成後正規化。另見 labs/loop_depth.py，保留 22 層與實際 Q、KV 頭數，只縮小寬度和詞表。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "nanbeige-42"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["stack_calls"] == 2 * result["unique_blocks"]
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
