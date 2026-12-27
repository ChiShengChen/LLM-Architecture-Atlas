"""Run from any directory. Mamba-2 · 2.7B / Structured state space duality.
比較局部卷積與後續狀態傳遞。第一代只保留小型選擇掃描，第二代展開單頭 SSD 下三角矩陣，沒有硬體優化。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "mamba-2"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
