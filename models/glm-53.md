[← 全部模型](../README.md)　·　[上一篇](mistral-large-4.md)　·　[下一篇](qwen-38.md)　·　[研究比較](../docs/survey.md)

# GLM-5.3

108　/　2026　/　Z.ai　/　**原始設定或模型卡**

設定中 index_topk_freq 為 4，候選上限為 2,048，前三層是稠密 FFN。

[![GLM-5.3 · Index frequency 4 · top 2,048](../diagrams/glm-53.svg)](../diagrams/glm-53.svg)

## 適合與限制

- **優點**　重用候選位置可減少反覆搜尋的開銷，適合長記錄反覆查詢。
- **限制**　層間候選不是完全獨立，若後層需要另一段證據，舊選擇可能造成限制。

## 結構與證據

DSA + MLA | partial RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 78 |
| 主線寬度 | 6,144 |
| Q 頭 | 64 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 154,880 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |
| KV 潛在維度 | 512 |
| 索引預算 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先以小型索引投影選兩個可見位置，再用 MLA 內容分數加權。教學版保留稠密分數矩陣，不能測稀疏加速。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/glm-53.py
```

[入口及斷言](../examples/glm-53.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 查核來源

1. [zai-org/GLM-5.3 / config.json](https://huggingface.co/zai-org/GLM-5.3/blob/main/config.json)
2. [模型卡 · zai-org/GLM-5.3](https://huggingface.co/zai-org/GLM-5.3)
