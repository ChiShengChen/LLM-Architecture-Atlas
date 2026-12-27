[← 全部模型](../README.md)　·　[上一篇](transformer-xl.md)　·　[下一篇](albert.md)　·　[研究比較](../docs/survey.md)

# RoBERTa Base

005　/　2019　/　Meta　/　**原始設定或模型卡**

保留雙向主幹，取消下一句預測並動態更換遮罩。設定的 514 列位置包含特殊索引。

## 官方論文與程式

- **論文／技術報告**　[RoBERTa: A Robustly Optimized BERT Pretraining Approach](https://arxiv.org/abs/1907.11692)
- **官方專案**　[Meta · fairseq / RoBERTa](https://github.com/facebookresearch/fairseq/blob/main/examples/roberta/README.md)
- **原廠模型**　[FacebookAI/roberta-base](https://huggingface.co/FacebookAI/roberta-base)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/roberta.py)

[![RoBERTa Base · Dynamic masking during training](../diagrams/roberta.svg)](../diagrams/roberta.svg)

## 適合與限制

- **優點**　同一例句在不同輪次可產生不同預測位置，便於研究資料配方。
- **限制**　與 BERT 同時改了資料量、批次與訓練長度，成績差不能全部歸給動態遮罩。

## 結構與證據

MHA | learned | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 12 |
| 主線寬度 | 768 |
| Q 頭 | 12 |
| KV 頭 | 12 |
| 每頭寬度 | 64 |
| 中間維度 | 3,072 |
| 詞表列數 | 50,265 |
| 位置欄位 | 514 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

將中間位置遮住，再改動最末詞元。觀察其左方表示是否隨之改變。只測雙向可見性，省略蒸餾、遮罩訓練與分類微調。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/roberta.py
```

[入口及斷言](../examples/roberta.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [FacebookAI/roberta-base / config.json](https://huggingface.co/FacebookAI/roberta-base/blob/main/config.json)
