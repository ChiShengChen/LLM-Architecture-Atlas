[← 全部模型](../README.md)　·　[上一篇](gemma-2.md)　·　[下一篇](qwen-25.md)　·　[研究比較](../docs/survey.md)

# Llama 3.1 · 8B

047　/　2024　/　Meta　/　**原廠資料＋轉換設定**

保留 8B 的 32 層與 8 組 KV，改變 RoPE 頻率縮放來支援更長的位置範圍。

## 官方論文與程式

- **論文／技術報告**　[The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783)
- **模型實作**　[Meta · Llama 3 系列 / model.py](https://github.com/meta-llama/llama-models/blob/main/models/llama3/model.py)
- **原廠模型**　[meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llama-31.py)

[![Llama 3.1 · 8B · Extended rotary frequencies](../diagrams/llama-31.svg)](../diagrams/llama-31.svg)

## 適合與限制

- **優點**　可在相同維度下觀察 8K 到 128K 的快取成長，以及位置插值對遠距的影響。
- **限制**　位置延伸並未減少完整注意力的配對數，128K 預填仍需大量計算。

## 結構與證據

GQA | scaled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 14,336 |
| 詞表列數 | 128,256 |
| 位置欄位 | 131,072 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llama-31.py
```

[入口及斷言](../examples/llama-31.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [unsloth/Meta-Llama-3.1-8B / config.json](https://huggingface.co/unsloth/Meta-Llama-3.1-8B/blob/main/config.json)
