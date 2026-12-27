[← 全部模型](../README.md)　·　[上一篇](gpt-1.md)　·　[下一篇](gpt-2.md)　·　[研究比較](../docs/survey.md)

# BERT Base · uncased

002　/　2018　/　Google　/　**原始設定或模型卡**

字詞、位置與句段嵌入相加。遮住的是待猜字詞，注意力本身可以看左右兩側。

## 官方論文與程式

- **論文／技術報告**　[BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805)
- **模型實作**　[Google Research · modeling.py](https://github.com/google-research/bert/blob/master/modeling.py)
- **轉換／託管權重**　[google-bert/bert-base-uncased](https://huggingface.co/google-bert/bert-base-uncased)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/bert.py)

[![BERT Base · uncased · Two-sided masked prediction](../diagrams/bert.svg)](../diagrams/bert.svg)

## 適合與限制

- **優點**　右側上下文能消除同音或多義詞歧義，適合抽取和分類。
- **限制**　直接拿雙向遮罩模型做逐字續寫會改變訓練條件，不能沿用一般因果快取。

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
| 詞表列數 | 30,522 |
| 位置欄位 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

將中間位置遮住，再改動最末詞元。觀察其左方表示是否隨之改變。只測雙向可見性，省略蒸餾、遮罩訓練與分類微調。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/bert.py
```

[入口及斷言](../examples/bert.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [google-bert/bert-base-uncased / config.json](https://huggingface.co/google-bert/bert-base-uncased/blob/main/config.json)
