"""Run from any directory. Gemini 1.0 Pro / Native multimodal family.
以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "gemini-1"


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
