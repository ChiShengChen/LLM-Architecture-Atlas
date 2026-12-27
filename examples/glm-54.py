"""Run from any directory. GLM-5.4 / 28 shared layers · 2 passes.
以單一區塊呼叫兩遍測試權重共享。內部 FFN 使用示例值，沒有重現第二輪的跨輪 KV 重用，未知規格保持空白。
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
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
