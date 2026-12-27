"""Run from any directory. GPT-6.3 Astra / Persistent reasoning option.
從不同修訂版恢復最近一次已驗證的數值，刻意加入較新但未驗證的紀錄。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gpt-63-astra"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["positive_pass"] and result["negative_rejected"]
    assert result["dry_run_payload"]["model"] == "gpt-6.3-astra"
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
