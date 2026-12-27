"""Run from any directory. Claude Haiku 5.5 / Classification and routing.
用明訂的難度門檻驗證路由決策。這是範例用戶端規則，未嘗試模擬內部路由器。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "claude-haiku-55"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["positive_pass"] and result["negative_rejected"]
    assert result["dry_run_payload"]["model"] == "claude-haiku-5-5"
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
