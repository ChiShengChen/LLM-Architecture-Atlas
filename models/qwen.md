[← 全部模型](../README.md)　·　[上一篇](llama-2.md)　·　[下一篇](mistral.md)　·　[研究比較](../docs/survey.md)

# Qwen · 7B

024　/　2023　/　Alibaba　/　**原始設定或模型卡**

設定的 seq_length 為 8,192，max_position_embeddings 為 32,768。門控雙分支合計 22,016，每支 11,008。

## 官方論文與程式

- **論文／技術報告**　[Qwen Technical Report](https://arxiv.org/abs/2309.16609)
- **模型實作**　[Qwen · modeling_qwen.py](https://huggingface.co/Qwen/Qwen-7B/blob/main/modeling_qwen.py)
- **原廠模型**　[Qwen/Qwen-7B](https://huggingface.co/Qwen/Qwen-7B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen.py)

[![Qwen · 7B · Dynamic NTK · base 8,192](../diagrams/qwen.svg)](../diagrams/qwen.svg)

## 適合與限制

- **優點**　動態調整旋轉尺度提供延伸長度的實驗入口，較大詞表便於觀察中文分詞。
- **限制**　位置縮放改變頻率，設定上限不能當作長文件資訊提取能力的證明。

## 結構與證據

MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 11,008 |
| 詞表列數 | 151,936 |
| 位置欄位 | 32,768 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen.py
```

[入口及斷言](../examples/qwen.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen-7B / config.json](https://huggingface.co/Qwen/Qwen-7B/blob/main/config.json)
