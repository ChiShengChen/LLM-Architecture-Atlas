[← 全部模型](../README.md)　·　[上一篇](gpt-2.md)　·　[下一篇](roberta.md)　·　[研究比較](../docs/survey.md)

# Transformer-XL · WT103

004　/　2019　/　CMU / Google　/　**原始設定或模型卡**

每層讀取上一段已停止梯度的隱狀態。1,600 指這份設定的記憶長度，並非硬性全文上限。

[![Transformer-XL · WT103 · 1,600 cached positions](../diagrams/transformer-xl.svg)](../diagrams/transformer-xl.svg)

## 適合與限制

- **優點**　下一段第一個詞能利用上一段末尾，降低分段邊界造成的資訊中斷。
- **限制**　跨段狀態雖然可讀，梯度無法沿著分離的記憶一路傳回先前段落。

## 結構與證據

Segment memory | relative | ReLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 18 |
| 主線寬度 | 1,024 |
| Q 頭 | 16 |
| KV 頭 | 16 |
| 每頭寬度 | 64 |
| 中間維度 | 4,096 |
| 詞表列數 | 267,735 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

把前段隱向量停止梯度後拼回記憶。距離採簡化分桶，省略完整相對位移公式。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/transformer-xl.py
```

[入口及斷言](../examples/transformer-xl.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 查核來源

1. [transfo-xl/transfo-xl-wt103 / config.json](https://huggingface.co/transfo-xl/transfo-xl-wt103/blob/main/config.json)
2. [arXiv · 1901.02860](https://arxiv.org/abs/1901.02860)
