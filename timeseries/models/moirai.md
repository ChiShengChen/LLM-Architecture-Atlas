# Moirai　·　變量數不同怎麼共用主幹

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[下一篇](moiraimoe.md)

**TS 16　/　2024**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/moirai.svg)

用不同大小的片段投影適應取樣頻率，再把各變量的片段展開。注意力以是否同一變量的偏置表示通道關係，輸出採混合分布。

## 官方論文與程式

- 原始論文　[Unified Training of Universal Time Series Forecasting Transformers](https://arxiv.org/abs/2402.02592)
- 系列程式　[github.com/SalesforceAIResearch/uni2ts](https://github.com/SalesforceAIResearch/uni2ts)

[![Moirai architecture](../diagrams/moirai.svg)](../diagrams/moirai.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Same / other variate。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一模型可以面對變量數不同的資料集。 |
| 限制 | 展開後的序列隨變量和片段數相乘，密集注意力成本增加很快。 |
| 建議驗證 | 同步重排通道與變量標記，再只交換數值，檢查輸出是否對排列一致。 |

## Python 最小實驗

對兩組變量標籤做一對一改名，檢查同源／異源關係矩陣是否改變。

```bash
python timeseries/demo.py moirai
```

[定位到實作](../demo.py#L136)　·　[四組跨架構對照](../experiments.py)

```json
{
  "same_source": [
    [
      1,
      1,
      0,
      0
    ],
    [
      1,
      1,
      0,
      0
    ],
    [
      0,
      0,
      1,
      1
    ],
    [
      0,
      0,
      1,
      1
    ]
  ],
  "renamed_equal": true
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
