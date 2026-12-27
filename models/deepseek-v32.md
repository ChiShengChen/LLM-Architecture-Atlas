[← 全部模型](../README.md)　·　[上一篇](kimi-linear.md)　·　[下一篇](mistral-large-3.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V3.2

080　/　2025　/　DeepSeek　/　**原始設定或模型卡**

先用較輕量的索引器選候選位置，再讓主要注意力從中讀取。位置選擇和 FFN 專家選擇是兩個不同的 top-k。

[![DeepSeek-V3.2 · Indexer selects up to 2,048](../diagrams/deepseek-v32.svg)](../diagrams/deepseek-v32.svg)

## 適合與限制

- **優點**　長序列時可減少主注意力要評分的鍵，並保留 MLA 的壓縮表示。
- **限制**　若關鍵證據沒進候選集合，後續主注意力就無法在該層找回它。

## 結構與證據

DSA + MLA | decoupled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 61 |
| 主線寬度 | 7,168 |
| Q 頭 | 128 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 129,280 |
| 位置欄位 | 163,840 |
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
python examples/deepseek-v32.py
```

[入口及斷言](../examples/deepseek-v32.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 查核來源

1. [deepseek-ai/DeepSeek-V3.2 / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V3.2/blob/main/config.json)
2. [arXiv · 2512.02556](https://arxiv.org/abs/2512.02556)
3. [模型卡 · deepseek-ai/DeepSeek-V3.2](https://huggingface.co/deepseek-ai/DeepSeek-V3.2)
