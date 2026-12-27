"""Run from any directory. Grok-1 · 314B / 48 Q heads · 8 experts.
在分支入口與回到殘差前都做正規化。用短視窗觀察不同可見範圍，保留代表性局部和全域順序。 保留 top-2，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。 專家門控為示意版本。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "grok-1"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["tiny_router"]["top"] == 2
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
