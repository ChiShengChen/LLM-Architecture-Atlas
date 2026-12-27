[← 全部模型](../README.md)　·　[上一篇](qwen-15.md)　·　[下一篇](grok-1.md)　·　[研究比較](../docs/survey.md)

# Gemma · 7B

038　/　2024　/　Google　/　**原廠資料＋轉換設定**

16 個頭各有 256 個通道，注意力投影總寬 4,096，大於 3,072 維主幹。

## 官方論文與程式

- **論文／技術報告**　[Gemma: Open Models Based on Gemini Research and Technology](https://arxiv.org/abs/2403.08295)
- **模型實作**　[Google DeepMind · Gemma 共用實作](https://github.com/google-deepmind/gemma)
- **原廠模型**　[google/gemma-7b](https://huggingface.co/google/gemma-7b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemma.py)

[![Gemma · 7B · 256 channels per head](../diagrams/gemma.svg)](../diagrams/gemma.svg)

## 適合與限制

- **優點**　可分別調整注意力內部寬度與殘差寬度，並用 GELU 門控研究特徵選擇。
- **限制**　把頭寬硬寫成主幹寬度除以頭數會得到 192，既不相容也低估快取。

## 結構與證據

MHA | RoPE | GeGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 28 |
| 主線寬度 | 3,072 |
| Q 頭 | 16 |
| KV 頭 | 16 |
| 每頭寬度 | 256 |
| 中間維度 | 24,576 |
| 詞表列數 | 256,000 |
| 位置欄位 | 8,192 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gemma.py
```

[入口及斷言](../examples/gemma.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [unsloth/gemma-7b / config.json](https://huggingface.co/unsloth/gemma-7b/blob/main/config.json)
