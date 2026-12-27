# Timer　·　如何從連續片段學預測

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](chronos.md)　·　[下一篇](ttm.md)

**TS 08　/　2024**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/timer.svg)

把不同來源的序列整理成單序列樣本，利用每個已知片段預測下一片段。訓練時多個位置可以同時提供目標。

## 官方論文與程式

- 原始論文／技術報告　[Timer: Generative Pre-trained Transformers Are Large Time Series Models](https://arxiv.org/abs/2402.02368)
- 作者程式　[github.com/thuml/Large-Time-Series-Model](https://github.com/thuml/Large-Time-Series-Model)

[![Timer architecture](../diagrams/timer.svg)](../diagrams/timer.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Shift by one patch。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能沿用同一個因果目標處理不同時間尺度的資料。 |
| 限制 | 平方誤差偏好條件平均，多種互斥的未來可能被平均成不存在的軌跡。 |
| 建議驗證 | 設計等可能上升和下降兩種軌跡，分別看平均損失與是否命中其中一條。 |

## Python 最小實驗

兩種同樣可能的下一段，平方誤差最小的條件均值會落在哪裡？

```bash
python timeseries/demo.py timer
```

[定位到實作](../demo.py#L85)　·　[四組跨架構對照](../experiments.py)

```json
{
  "mse_optimum": [
    0,
    0
  ],
  "in_support": false
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
