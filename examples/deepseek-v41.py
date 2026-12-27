"""Run from any directory. DeepSeek-V4.1 Flash 1214 / 20 causal encoder + 20 decoder.
取一層因果編碼和一層因果解碼。後者讀取編碼狀態，保留過去遮罩。省略跨多層的 KV 重用、Engram 和草稿預測。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "deepseek-v41"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["tiny_router"]["top"] == 6
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
