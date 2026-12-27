[← 全部模型](../README.md)　·　[上一篇](kimi-k31.md)　·　[下一篇](deepseek-v41.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/qwen4.md)

# Qwen4 · 35B-A3B

114　/　2026　/　Alibaba　/　**原始設定或模型卡**

三層 Gated DeltaNet 配一層 QSA，最多 512 個四詞元區塊。35B 主幹之外另有 20B n-gram 表和 2B MTP，殘差有四路。

## 官方論文與程式

- **模型卡**　[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **官方專案**　[QwenLM · Qwen4 與 3.8-Flash-Next 共用專案](https://github.com/QwenLM/Qwen4)
- **原廠模型**　[Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **架構前作**　[Qwen3.8-Next · Qwen4 模型卡引用的設計報告](https://github.com/QwenLM/Qwen4/blob/main/tech_report.pdf)

Qwen4 模型卡另引用 Qwen3.8-Next 架構報告，兩者分開列出。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-4.py)

[![Qwen4 · 35B-A3B · 10 cycles · 512 sparse blocks](../diagrams/qwen-4.svg)](../diagrams/qwen-4.svg)

## 適合與限制

- **優點**　大部分層維持固定狀態，稀疏層另能找回遠距區塊，長上下文兩種路徑可分開測。
- **限制**　只照 35B 標籤估權重會漏掉額外表和預測模組，查表移出 GPU 也有傳輸成本。

## 結構與證據

DeltaNet / QSA | partial MRoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 40 |
| 主線寬度 | 2,048 |
| 注意力分支 Q 頭 | 16 |
| 注意力分支 KV 頭 | 2 |
| 注意力分支 每頭寬度 | 256 |
| 每專家中間維度 | 512 |
| 詞表列數 | 248,320 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 索引 token 預算 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

交替差分狀態與小區塊選取，加入二元組查表和單路門控近似。未複製多路門控、完整 n-gram 表或 MTP。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-4.py
```

[入口及斷言](../examples/qwen-4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen4-35B-A3B / config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json)
2. [huggingface.co · qwen4](https://huggingface.co/blog/qwen4)
