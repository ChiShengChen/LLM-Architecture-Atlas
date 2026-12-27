[← 全部模型](../README.md)　·　[上一篇](kimi-k25.md)　·　[下一篇](qwen-35.md)　·　[研究比較](../docs/survey.md)

# Nanbeige 4.1 · 3B

099　/　2026　/　Nanbeige　/　**原始設定或模型卡**

保留作 4.2 的對照。此版是 32 層、2,560 維，20 個查詢頭共用 4 組 KV。

## 官方論文與程式

- **論文／技術報告**　[Nanbeige4.1-3B: A Small General Model that Reasons, Aligns, and Acts](https://arxiv.org/abs/2602.13367)
- **使用範例**　[Nanbeige · Quickstart](https://huggingface.co/Nanbeige/Nanbeige4.1-3B#quickstart)
- **原廠模型**　[Nanbeige/Nanbeige4.1-3B](https://huggingface.co/Nanbeige/Nanbeige4.1-3B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/nanbeige-41.py)

[![Nanbeige 4.1 · 3B · 32 distinct decoder layers](../diagrams/nanbeige-41.svg)](../diagrams/nanbeige-41.svg)

## 適合與限制

- **優點**　單次穿過堆疊，能與迴圈版本直接比對層別啟動及快取配置。
- **限制**　兩版同時改變寬度和頭數，實測差異不能全歸因於是否共用權重。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 2,560 |
| Q 頭 | 20 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 中間維度 | 10,496 |
| 詞表列數 | 166,144 |
| 位置欄位 | 262,144 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/nanbeige-41.py
```

[入口及斷言](../examples/nanbeige-41.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Nanbeige/Nanbeige4.1-3B / config.json](https://huggingface.co/Nanbeige/Nanbeige4.1-3B/blob/main/config.json)
