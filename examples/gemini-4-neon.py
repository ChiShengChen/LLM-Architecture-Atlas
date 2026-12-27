"""Run from any directory. Gemini 4 Neon / Fast task completion.
用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gemini-4-neon"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["positive_pass"] and result["negative_rejected"]
    assert result["dry_run_payload"]["model"] == "gemini-4-neon"
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
