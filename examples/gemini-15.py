"""Run from any directory. Gemini 1.5 Pro / MoE · public description.
以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gemini-15"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["positive_pass"] and result["negative_rejected"]
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
