[← 全部模型](../README.md)　·　[上一篇](grok-1.md)　·　[下一篇](llama-3.md)　·　[研究比較](../docs/survey.md)

# Jamba · v0.1

040　/　2024　/　AI21　/　**原始設定或模型卡**

每八層有一層注意力，每隔一層以 MoE 取代稠密 FFN。兩個週期須分開計數。

## 官方論文與程式

- **論文／技術報告**　[Jamba: A Hybrid Transformer-Mamba Language Model](https://arxiv.org/abs/2403.19887)
- **模型實作**　[AI21 Labs · modeling_jamba.py](https://huggingface.co/ai21labs/Jamba-v0.1/blob/main/modeling_jamba.py)
- **原廠模型**　[ai21labs/Jamba-v0.1](https://huggingface.co/ai21labs/Jamba-v0.1)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/jamba.py)

[![Jamba · v0.1 · 4 attention + 28 Mamba](../diagrams/jamba.svg)](../diagrams/jamba.svg)

## 適合與限制

- **優點**　保留少數可直接回看歷史的層，減少逐層累積 KV 的數量。
- **限制**　執行器需要同時管理狀態、KV 及路由派發，不能只使用單一快取格式。

## 結構與證據

Mamba / GQA | state + attn | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| 注意力分支 Q 頭 | 32 |
| 注意力分支 KV 頭 | 8 |
| 注意力分支 每頭寬度 | 128 |
| 每專家中間維度 | 14,336 |
| 詞表列數 | 65,536 |
| 位置欄位 | 262,144 |
| 候選專家 | 16 |
| 每次選取 | 2 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

取一個八層週期，穿插選擇掃描、一次注意力及隔層專家。每種運算都使用教學尺寸。 保留 top-2，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/jamba.py
```

[入口及斷言](../examples/jamba.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [ai21labs/Jamba-v0.1 / config.json](https://huggingface.co/ai21labs/Jamba-v0.1/blob/main/config.json)
