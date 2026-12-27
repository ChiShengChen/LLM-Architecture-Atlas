"""Run from any directory. GLM-5.4 / 78 layers · 106 visits.
以單一稀疏區塊呼叫兩遍測試權重共享。完整深度由設定計算，縮小版未執行前後段及跨輪 KV 重用。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "glm-54"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["stack_calls"] == 2 * result["unique_blocks"]
    assert result["tiny_router"]["top"] == 8
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
