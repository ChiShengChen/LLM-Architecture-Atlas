"""Run from any directory. GPT-6.2 Sol / Coordinated tool use.
用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gpt-62-sol"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["positive_pass"] and result["negative_rejected"]
    assert result["dry_run_payload"]["model"] == "gpt-6.2-sol"
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
