[← 全部模型](../README.md)　·　[上一篇](phi-4.md)　·　[下一篇](gpt-4o.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V3

052　/　2024　/　DeepSeek　/　**原始設定或模型卡**

前三層用稠密 FFN，後續從 256 個專家選 8 個再加 1 個共享專家。多 token 預測是額外訓練目標。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)
- **模型實作**　[DeepSeek · V3 inference/model.py](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py)
- **原廠模型**　[deepseek-ai/DeepSeek-V3](https://huggingface.co/deepseek-ai/DeepSeek-V3)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-v3.py)

[![DeepSeek-V3 · 3 dense then 58 routed](../diagrams/deepseek-v3.svg)](../diagrams/deepseek-v3.svg)

## 適合與限制

- **優點**　可在路由稀疏化之外獨立壓縮歷史表示，分別處理容量與快取問題。
- **限制**　專家配置、負載控制與 MLA 核心均影響吞吐，僅以啟用參數量估算會失準。

## 結構與證據

MLA | decoupled RoPE | SwiGLU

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
| 位置鍵維度 | 64 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-v3.py
```

[入口及斷言](../examples/deepseek-v3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-V3 / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/config.json)
