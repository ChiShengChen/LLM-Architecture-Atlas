"""Run from any directory. DeepSeek-V4 Flash / 43 blocks · 512 candidates.
把相鄰兩個已完成的 token 平均，從以前的區塊取候選並保留局部原值。僅測壓縮和因果遮罩，省略 HCA、mHC 及可學壓縮器。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo import main, run

MODEL_ID = "deepseek-v4-flash"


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
