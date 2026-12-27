[← 全部模型](../README.md)　·　[上一篇](roberta.md)　·　[下一篇](distilbert.md)　·　[研究比較](../docs/survey.md)

# ALBERT Base v2

006　/　2019　/　Google　/　**原始設定或模型卡**

先用 128 維查表再投影到 768 維，單一層群反覆呼叫 12 次。

## 官方論文與程式

- **論文／技術報告**　[ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942)
- **模型實作**　[Google Research · modeling.py](https://github.com/google-research/albert/blob/master/modeling.py)
- **轉換／託管權重**　[albert/albert-base-v2](https://huggingface.co/albert/albert-base-v2)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/albert.py)

[![ALBERT Base v2 · 128 to 768 · shared block](../diagrams/albert.svg)](../diagrams/albert.svg)

## 適合與限制

- **優點**　縮小詞表矩陣且共用深度參數，可容納更多優化器狀態。
- **限制**　仍需依序完成 12 次運算，同一組權重也要兼顧不同深度的角色。

## 結構與證據

MHA | learned | GELU

| 欄位 | 數值 |
|---|---:|
| 獨立層數 | 1 |
| 主線寬度 | 768 |
| Q 頭 | 12 |
| KV 頭 | 12 |
| 每頭寬度 | 64 |
| 中間維度 | 3,072 |
| 詞表列數 | 30,000 |
| 位置欄位 | 512 |
| 執行趟數 | 12 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

將中間位置遮住，再改動最末詞元。觀察其左方表示是否隨之改變。只測雙向可見性，省略蒸餾、遮罩訓練與分類微調。 輸入先投影，單個區塊實際共用 12 次。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/albert.py
```

[入口及斷言](../examples/albert.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [albert/albert-base-v2 / config.json](https://huggingface.co/albert/albert-base-v2/blob/main/config.json)
