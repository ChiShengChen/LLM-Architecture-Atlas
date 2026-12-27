"""Run from any directory. Claude Sonnet 5.6 / High-volume analysis.
用固定欄位測試 JSON 型別，把數字字串列為反例。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "claude-sonnet-56"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["positive_pass"] and result["negative_rejected"]
    assert result["dry_run_payload"]["model"] == "claude-sonnet-5-6"
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
