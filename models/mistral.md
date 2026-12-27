[← 全部模型](../README.md)　·　[上一篇](qwen.md)　·　[下一篇](llava-15.md)　·　[研究比較](../docs/survey.md)

# Mistral · 7B v0.1

025　/　2023　/　Mistral AI　/　**原始設定或模型卡**

每層只直接讀最近 4,096 個位置，32,768 是設定位置值。資訊可逐層從更遠位置傳來。

## 官方論文與程式

- **論文／技術報告**　[Mistral 7B](https://arxiv.org/abs/2310.06825)
- **模型實作**　[Mistral AI · mistral-inference](https://github.com/mistralai/mistral-inference)
- **原廠模型**　[mistralai/Mistral-7B-v0.1](https://huggingface.co/mistralai/Mistral-7B-v0.1)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mistral.py)

[![Mistral · 7B v0.1 · Window of 4,096 tokens](../diagrams/mistral.svg)](../diagrams/mistral.svg)

## 適合與限制

- **優點**　使用循環快取時，歷史 KV 空間可受視窗寬度限制。
- **限制**　很早的線索要經過多層接力，視窗外兩點沒有單層直接連線。

## 結構與證據

Sliding GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 14,336 |
| 詞表列數 | 32,000 |
| 位置欄位 | 32,768 |
| 局部視窗 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/mistral.py
```

[入口及斷言](../examples/mistral.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [mistralai/Mistral-7B-v0.1 / config.json](https://huggingface.co/mistralai/Mistral-7B-v0.1/blob/main/config.json)
