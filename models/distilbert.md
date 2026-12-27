[← 全部模型](../README.md)　·　[上一篇](albert.md)　·　[下一篇](t5.md)　·　[研究比較](../docs/survey.md)

# DistilBERT · uncased

007　/　2019　/　Hugging Face　/　**原始設定或模型卡**

教師分布只在蒸餾時提供監督，部署時執行六層學生，保留 768 維表示。

## 官方論文與程式

- **論文／技術報告**　[DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter](https://arxiv.org/abs/1910.01108)
- **模型實作**　[Hugging Face · modeling_distilbert.py](https://github.com/huggingface/transformers/blob/main/src/transformers/models/distilbert/modeling_distilbert.py)
- **原廠模型**　[distilbert/distilbert-base-uncased](https://huggingface.co/distilbert/distilbert-base-uncased)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/distilbert.py)

[![DistilBERT · uncased · 6 student blocks](../diagrams/distilbert.svg)](../diagrams/distilbert.svg)

## 適合與限制

- **優點**　較 BERT Base 少一半編碼層，適合延遲敏感的分類流程。
- **限制**　少了句段嵌入且深度較低，句對任務應獨立量測，不能假定與教師等價。

## 結構與證據

MHA | learned | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 6 |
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
python examples/distilbert.py
```

[入口及斷言](../examples/distilbert.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [distilbert/distilbert-base-uncased / config.json](https://huggingface.co/distilbert/distilbert-base-uncased/blob/main/config.json)
