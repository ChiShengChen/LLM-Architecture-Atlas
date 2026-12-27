"""Run from any directory. Kimi Linear · 48B-A3B / 20 KDA and 7 MLA.
用逐通道遺忘控制矩陣狀態，取三層遞迴加一層潛在讀取。未展開 AttnRes 或專屬核函數。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "kimi-linear"


def experiment(seed=7):
    result = run(MODEL_ID, seed=seed)
    assert result["output"] == [1, 12, 67]
    assert result["earlier_logit_change"] < 1e-5
    assert result["tiny_router"]["top"] == 8
    return result


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import json
        print(json.dumps(experiment(), ensure_ascii=False, indent=2))
    else:
        main(MODEL_ID)
