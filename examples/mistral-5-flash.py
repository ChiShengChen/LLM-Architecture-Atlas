"""Run from any directory. Mistral 5 Flash Preview / 1,536-wide expert bottleneck.
示範不注入旋轉位置、選擇歷史位置、經降維後分派專家。省略跨層索引快取、低精度核心與額外捷徑。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-10，候選專家池縮到 20 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 524,288 bytes。此值未扣視窗或投影共用，並非全網實測。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "mistral-5-flash"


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
