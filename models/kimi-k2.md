[← 全部模型](../README.md)　·　[上一篇](ernie-45.md)　·　[下一篇](smollm-3.md)　·　[研究比較](../docs/survey.md)

# Kimi K2 · Base

068　/　2025　/　Moonshot　/　**原始設定或模型卡**

K2 基座每層使用 64 個查詢頭，路由從 384 條候選分支選 8 個，另有共享專家。

## 官方論文與程式

- **論文／技術報告**　[Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534)
- **模型實作**　[Moonshot · modeling_deepseek.py](https://huggingface.co/moonshotai/Kimi-K2-Base/blob/main/modeling_deepseek.py)
- **原廠模型**　[moonshotai/Kimi-K2-Base](https://huggingface.co/moonshotai/Kimi-K2-Base)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/kimi-k2.py)

[![Kimi K2 · Base · 384-way expert bank](../diagrams/kimi-k2.svg)](../diagrams/kimi-k2.svg)

## 適合與限制

- **優點**　用較多候選專家保留高參數容量，並保留 MLA 的歷史壓縮。
- **限制**　即使每步只路由到小部分，完整專家庫仍近兆級，部署需規劃分片。

## 結構與證據

MLA | decoupled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 61 |
| 主線寬度 | 7,168 |
| Q 頭 | 64 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 163,840 |
| 位置欄位 | 131,072 |
| 候選專家 | 384 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 1 |
| KV 潛在維度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/kimi-k2.py
```

[入口及斷言](../examples/kimi-k2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [moonshotai/Kimi-K2-Base / config.json](https://huggingface.co/moonshotai/Kimi-K2-Base/blob/main/config.json)
