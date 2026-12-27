[← 全部模型](../README.md)　·　[上一篇](palm.md)　·　[下一篇](bloom.md)　·　[研究比較](../docs/survey.md)

# OPT · 6.7B

015　/　2022　/　Meta　/　**原始設定或模型卡**

這個尺寸採用 Pre-LN 和 ReLU，保留 GPT 式學習位置，適合把 FFN 啟動函數獨立抽換。

## 官方論文與程式

- **論文／技術報告**　[OPT: Open Pre-trained Transformer Language Models](https://arxiv.org/abs/2205.01068)
- **訓練框架**　[Meta · metaseq](https://github.com/facebookresearch/metaseq)
- **原廠模型**　[facebook/opt-6.7b](https://huggingface.co/facebook/opt-6.7b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/opt.py)

[![OPT · 6.7B · ReLU decoder reference](../diagrams/opt.svg)](../diagrams/opt.svg)

## 適合與限制

- **優點**　不需門控投影即可搭出前饋層，可直接比較稀疏啟動比例。
- **限制**　位置查表限制延長上下文，ReLU 的負半軸梯度為零，應觀察不活躍通道。

## 結構與證據

MHA | learned | ReLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 16,384 |
| 詞表列數 | 50,272 |
| 位置欄位 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先正規化再進入因果注意力與前饋分支。以末端擾動驗證沒有未來資訊洩漏。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/opt.py
```

[入口及斷言](../examples/opt.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [facebook/opt-6.7b / config.json](https://huggingface.co/facebook/opt-6.7b/blob/main/config.json)
