"""Run from any directory. GPT-5.3 Codex / Agentic software work.
用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gpt-53-codex"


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
