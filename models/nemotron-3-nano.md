[← 全部模型](../README.md)　·　[上一篇](mistral-large-3.md)　·　[下一篇](o3-mini.md)　·　[研究比較](../docs/survey.md)

# Nemotron 3 Nano · 30B-A3B

082　/　2025　/　NVIDIA　/　**原始設定或模型卡**

設定字串以 M、E、星號分別指狀態層、專家層與注意力層。52 是操作序列長度，不能當作 52 對注意力和 FFN。

## 官方論文與程式

- **論文／技術報告**　[Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](https://arxiv.org/abs/2512.20848)
- **模型實作**　[NVIDIA · modeling_nemotron_h.py](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/main/modeling_nemotron_h.py)
- **原廠模型**　[nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/nemotron-3-nano.py)

[![Nemotron 3 Nano · 30B-A3B · 52 scheduled operations](../diagrams/nemotron-3-nano.svg)](../diagrams/nemotron-3-nano.svg)

## 適合與限制

- **優點**　可依硬體特性調配三種操作的比例，完整歷史只在少數注意力層出現。
- **限制**　傳統每層一份 KV 的估算不適用，還得計入狀態空間層與共享專家。

## 結構與證據

Mamba-2 / GQA | state + attn | Squared ReLU

| 欄位 | 數值 |
|---|---:|
| 排程操作數 | 52 |
| 主線寬度 | 2,688 |
| 注意力分支 Q 頭 | 32 |
| 注意力分支 KV 頭 | 2 |
| 注意力分支 每頭寬度 | 128 |
| 每專家中間維度 | 1,856 |
| 詞表列數 | 131,072 |
| 位置欄位 | 262,144 |
| 候選專家 | 128 |
| 每次選取 | 6 |
| 共享專家 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

按公開排程取開頭七個操作，各有獨立殘差。以矩陣式 SSD、專家和 GQA 對應三類操作。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 524,288 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/nemotron-3-nano.py
```

[入口及斷言](../examples/nemotron-3-nano.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 / config.json](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/main/config.json)
