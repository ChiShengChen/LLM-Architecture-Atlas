[← 全部模型](../README.md)　·　[上一篇](rwkv-4.md)　·　[下一篇](llama-2.md)　·　[研究比較](../docs/survey.md)

# Falcon · 7B

022　/　2023　/　TII　/　**原始設定或模型卡**

本尺寸開啟 multi_query 與 parallel_attn，71 個查詢頭共讀一個鍵值頭。

## 官方論文與程式

- **論文／技術報告**　[The Falcon Series of Open Language Models](https://arxiv.org/abs/2311.16867)
- **模型實作**　[TII · modeling_falcon.py](https://huggingface.co/tiiuae/falcon-7b/blob/main/modeling_falcon.py)
- **原廠模型**　[tiiuae/falcon-7b](https://huggingface.co/tiiuae/falcon-7b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/falcon.py)

[![Falcon · 7B · 71 query heads · one KV](../diagrams/falcon.svg)](../diagrams/falcon.svg)

## 適合與限制

- **優點**　解碼時需讀取的歷史 KV 較少，適合對照多查詢與分組查詢。
- **限制**　所有查詢都使用同一組鍵值表示，無法分組保留不同的投影。

## 結構與證據

MQA | RoPE | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,544 |
| Q 頭 | 71 |
| KV 頭 | 1 |
| 每頭寬度 | 64 |
| 詞表列數 | 65,024 |
| 公告上下文或輸入量級 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

注意力和前饋分支從同一個主線張量出發，計算後才一起加回。測試只重現資料依賴，沒有模擬兩張 GPU 同步執行。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 131,072 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/falcon.py
```

[入口及斷言](../examples/falcon.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [tiiuae/falcon-7b / config.json](https://huggingface.co/tiiuae/falcon-7b/blob/main/config.json)
