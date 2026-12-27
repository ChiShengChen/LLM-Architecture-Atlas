[← 全部模型](../README.md)　·　[上一篇](qwen-4.md)　·　[下一篇](minimax-m31.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V4.1 Flash 1214

115　/　2026　/　DeepSeek　/　**原始設定或模型卡**

前 20 層因果編碼，後 20 層解碼。解碼端的全域 KV 取自編碼端末層，仍只允許讀取過去。以 1214 設定對照首版技術報告。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://arxiv.org/abs/2609.19969)
- **模型實作**　[DeepSeek · 1214 版 inference/model.py](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/inference/model.py)
- **原廠模型**　[deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)

論文說明 Flash 架構。程式與權重均固定選用 1214 這個發布版。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-v41.py)

[![DeepSeek-V4.1 Flash 1214 · 20 causal encoder + 20 decoder](../diagrams/deepseek-v41.svg)](../diagrams/deepseek-v41.svg)

## 適合與限制

- **優點**　輸入很長、輸出較短時，可利用因果編碼結果避免在每個解碼層重建全域記憶。
- **限制**　跨段共用 KV 使位置對齊更重要，若把它當作可雙向看未來的編碼器就會洩漏答案。

## 結構與證據

CSA2 + shared KV | compressed RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 40 |
| 主線寬度 | 5,120 |
| Q 頭 | 64 |
| 每頭寬度 | 512 |
| 每專家中間維度 | 2,304 |
| 詞表列數 | 129,280 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 384 |
| 每次選取 | 6 |
| 共享專家 | 1 |
| 局部視窗 | 128 |
| 索引預算 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

取一層因果編碼和一層因果解碼。後者讀取編碼狀態，保留過去遮罩。省略跨多層的 KV 重用、Engram 和草稿預測。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-v41.py
```

[入口及斷言](../examples/deepseek-v41.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-V4.1-Flash-1214 / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/config.json)
2. [模型卡 · deepseek-ai/DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
