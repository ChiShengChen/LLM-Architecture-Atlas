[← 全部模型](../README.md)　·　[上一篇](jamba.md)　·　[下一篇](phi-3.md)　·　[研究比較](../docs/survey.md)

# Llama 3 · 8B

041　/　2024　/　Meta　/　**原廠資料＋轉換設定**

8B 主幹改用 8 個 KV 頭和 128,256 列詞表，和 Llama 2 的小尺寸配置不同。

## 官方論文與程式

- **模型卡**　[Meta Llama 3 · 8B](https://huggingface.co/meta-llama/Meta-Llama-3-8B)
- **模型實作**　[Meta · Llama 3 / model.py](https://github.com/meta-llama/llama3/blob/main/llama/model.py)
- **原廠模型**　[meta-llama/Meta-Llama-3-8B](https://huggingface.co/meta-llama/Meta-Llama-3-8B)
- **家族論文**　[The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783)

模型卡對應最初的 8B 版。家族論文另含後續版本的實驗。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llama-3.py)

[![Llama 3 · 8B · GQA reaches the 8B tier](../diagrams/llama-3.svg)](../diagrams/llama-3.svg)

## 適合與限制

- **優點**　四個查詢共用一組 KV，能在單機上觀察多輪生成的快取成長。
- **限制**　新詞表使舊版 token ID 與嵌入不相容，替換分詞器會改變所有輸入。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 14,336 |
| 詞表列數 | 128,256 |
| 位置欄位 | 8,192 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llama-3.py
```

[入口及斷言](../examples/llama-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [NousResearch/Meta-Llama-3-8B / config.json](https://huggingface.co/NousResearch/Meta-Llama-3-8B/blob/main/config.json)
