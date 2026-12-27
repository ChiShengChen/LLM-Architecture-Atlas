# Timer-XL　·　展平序列後怎麼防止偷看

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](moiraimoe.md)　·　[下一篇](tabpfn.md)

**TS 18　/　2024**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/timerxl.svg)

將多變量片段展平，透過 TimeAttention 在時間和變量間交換訊息，依時間順序定義可見範圍。

## 官方論文與程式

- 原始論文　[Timer-XL: Long-Context Transformers for Unified Time Series Forecasting](https://arxiv.org/abs/2410.04803)
- 作者程式　[github.com/thuml/Timer-XL](https://github.com/thuml/Timer-XL)

[![Timer-XL architecture](../diagrams/timerxl.svg)](../diagrams/timerxl.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Temporal mask。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能在共享主幹中利用其他通道的歷史和同時資訊。 |
| 限制 | 陣列位置和真實時間可能有不同順序，直接套一般下三角遮罩會產生錯誤。 |
| 建議驗證 | 改寫預測起點後的所有目標，已知端輸出應保持不變。 |

## Python 最小實驗

按變量優先展平。比較普通下三角遮罩與依實際時間產生的可見索引。

```bash
python timeseries/demo.py timerxl
```

[定位到實作](../demo.py#L151)　·　[四組跨架構對照](../experiments.py)

```json
{
  "query": [
    1,
    0
  ],
  "triangular": [
    [
      0,
      0
    ],
    [
      0,
      1
    ],
    [
      0,
      2
    ],
    [
      1,
      0
    ]
  ],
  "time_mask": [
    [
      0,
      0
    ],
    [
      1,
      0
    ]
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
