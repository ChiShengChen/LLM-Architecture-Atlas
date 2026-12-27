"""Run from any directory. ALBERT Base v2 / 128 to 768 · shared block.
將中間位置遮住，再改動最末詞元。觀察其左方表示是否隨之改變。只測雙向可見性，省略蒸餾、遮罩訓練與分類微調。 輸入先投影，單個區塊實際共用 12 次。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "albert"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] > 0
    assert result["stack_calls"] == 12 * result["unique_blocks"]
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
