[← 全部模型](../README.md)　·　[上一篇](glm-53.md)　·　[下一篇](kimi-k3.md)　·　[研究比較](../docs/survey.md)

# Qwen3.8 Flash Next

109　/　2026　/　Alibaba　/　**原始設定或模型卡**

將原本每四層一次的全域注意力改成以小區塊為單位的稀疏注意力，並加入 n-gram 記憶及門控殘差。

## 官方論文與程式

- **論文／技術報告**　[On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability](https://github.com/QwenLM/Qwen4/blob/main/tech_report.pdf)
- **官方專案**　[QwenLM · Qwen4 與 3.8-Flash-Next 共用專案](https://github.com/QwenLM/Qwen4)
- **原廠模型**　[Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-38.py)

[![Qwen3.8 Flash Next · Sparse micro-block lookup](../diagrams/qwen-38.svg)](../diagrams/qwen-38.svg)

## 適合與限制

- **優點**　遠距讀取可按區塊挑選，固定片語也有額外查表通道。
- **限制**　候選選取與 n-gram 表都要計入記憶體流量，主幹參數數量只涵蓋部分成本。

## 結構與證據

DeltaNet / QSA | partial MRoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 48 |
| 主線寬度 | 2,560 |
| 注意力分支 Q 頭 | 24 |
| 注意力分支 KV 頭 | 2 |
| 注意力分支 每頭寬度 | 256 |
| 每專家中間維度 | 640 |
| 詞表列數 | 248,320 |
| 位置欄位 | 262,144 |
| 候選專家 | 512 |
| 每次選取 | 10 |
| 共享專家 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

交替差分狀態與小區塊選取，加入二元組查表和單路門控近似。未複製多路門控、完整 n-gram 表或 MTP。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-10，候選專家池縮到 20 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-38.py
```

[入口及斷言](../examples/qwen-38.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3.8-Flash-Next / config.json](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/config.json)
