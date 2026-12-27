"""Run from any directory. Qwen3.8 Flash Next / Sparse micro-block lookup.
交替差分狀態與小區塊選取，加入二元組查表和單路門控近似。未複製多路門控、完整 n-gram 表或 MTP。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-10，候選專家池縮到 20 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "qwen-38"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["tiny_router"]["top"] == 10
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
