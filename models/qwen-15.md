[← 全部模型](../README.md)　·　[上一篇](deepseek-moe.md)　·　[下一篇](gemma.md)　·　[研究比較](../docs/survey.md)

# Qwen1.5 · 7B

037　/　2024　/　Alibaba　/　**原始設定或模型卡**

此尺寸仍是 32 對 32，使用 Qwen2 類別名稱也不代表已採分組鍵值。

## 官方論文與程式

- **技術文章**　[Introducing Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)
- **官方專案**　[QwenLM · Qwen 系列共用專案](https://github.com/QwenLM/Qwen3)
- **原廠模型**　[Qwen/Qwen1.5-7B](https://huggingface.co/Qwen/Qwen1.5-7B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-15.py)

[![Qwen1.5 · 7B · 32 independent KV heads](../diagrams/qwen-15.svg)](../diagrams/qwen-15.svg)

## 適合與限制

- **優點**　可固定位置機制，比較同家族改用 GQA 後的快取差異。
- **限制**　長上下文時要保留全部 32 頭的鍵與值，不能套用 Qwen2 7B 的記憶體預估。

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
python examples/qwen-15.py
```

[入口及斷言](../examples/qwen-15.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen1.5-7B / config.json](https://huggingface.co/Qwen/Qwen1.5-7B/blob/main/config.json)
