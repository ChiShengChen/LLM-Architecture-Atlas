"""Run from any directory. Mistral Large 4 · 1T-A52B / Shared candidate selection.
先以小型索引投影選兩個可見位置，再用 MLA 內容分數加權。教學版保留稠密分數矩陣，不能測稀疏加速。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-4，候選專家池縮到 8 個，使用簡化 softmax 路由。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "mistral-large-4"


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
