"""Run from any directory. gpt-oss · 120B / 4 of 128 · window 128.
運行一個局部和一個全域層，為 softmax 加入吸收機率的額外槽。門控用近似函數，省略量化和 Harmony 編碼。 保留 top-4，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gpt-oss-120b"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["tiny_router"]["top"] == 4
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
