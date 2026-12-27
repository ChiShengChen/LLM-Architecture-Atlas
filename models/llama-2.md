[← 全部模型](../README.md)　·　[上一篇](falcon.md)　·　[下一篇](qwen.md)　·　[研究比較](../docs/survey.md)

# Llama 2 · 70B

023　/　2023　/　Meta　/　**原廠資料＋轉換設定**

選 70B 是為了呈現 GQA。此版 64 個查詢頭只配 8 個 KV 頭，7B 和 13B 不套用這個數字。

## 官方論文與程式

- **論文／技術報告**　[Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288)
- **模型實作**　[Meta · llama/model.py](https://github.com/meta-llama/llama/blob/main/llama/model.py)
- **原廠模型**　[meta-llama/Llama-2-70b-hf](https://huggingface.co/meta-llama/Llama-2-70b-hf)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llama-2.py)

[![Llama 2 · 70B · 8 queries per KV group](../diagrams/llama-2.svg)](../diagrams/llama-2.svg)

## 適合與限制

- **優點**　同寬同長時只用標準 MHA 八分之一的 KV 元素，保留多組投影。
- **限制**　80 層仍然逐層保存長度相關快取，節省 KV 無法解決全部權重的載入需求。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 80 |
| 主線寬度 | 8,192 |
| Q 頭 | 64 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 28,672 |
| 詞表列數 | 32,000 |
| 位置欄位 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llama-2.py
```

[入口及斷言](../examples/llama-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [NousResearch/Llama-2-70b-hf / config.json](https://huggingface.co/NousResearch/Llama-2-70b-hf/blob/main/config.json)
