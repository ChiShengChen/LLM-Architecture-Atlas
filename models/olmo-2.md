[← 全部模型](../README.md)　·　[上一篇](qwen-25.md)　·　[下一篇](llama-33.md)　·　[研究比較](../docs/survey.md)

# OLMo 2 · 7B

049　/　2024　/　Allen AI　/　**原始設定或模型卡**

先正規化查詢與鍵，子層計算後再做 RMSNorm，最後加回主線。這和 GPT-1 的加完再正規化不同。

## 官方論文與程式

- **論文／技術報告**　[2 OLMo 2 Furious](https://arxiv.org/abs/2501.00656)
- **訓練框架**　[AllenAI · OLMo](https://github.com/allenai/OLMo)
- **原廠模型**　[allenai/OLMo-2-1124-7B](https://huggingface.co/allenai/OLMo-2-1124-7B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/olmo-2.py)

[![OLMo 2 · 7B · Normalize branch outputs](../diagrams/olmo-2.svg)](../diagrams/olmo-2.svg)

## 適合與限制

- **優點**　能隔離分支尺度和殘差累積的影響，並配合公開訓練資料研究穩定性。
- **限制**　把分支正規化誤移到加法之後會改變恆等路徑，無法沿用該檢查點。

## 結構與證據

QK-norm MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 11,008 |
| 詞表列數 | 100,352 |
| 位置欄位 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

在注意力和 FFN 輸出接 RMSNorm，再加回主線，並正規化 Q、K。觀察與加法後正規化不同的運算順序。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/olmo-2.py
```

[入口及斷言](../examples/olmo-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [allenai/OLMo-2-1124-7B / config.json](https://huggingface.co/allenai/OLMo-2-1124-7B/blob/main/config.json)
