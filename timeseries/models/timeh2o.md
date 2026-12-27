# TimeH2O · v1　·　一條歷史如何產生多個訓練起點

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](chronos3.md)

**TS 27　/　2026**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/timeh2o.svg)

以真實序列和時間因果模型產生的合成資料訓練。解碼器預測被留出的連續區間，另訓練轉接器接收已知未來共變量。

## 官方論文與程式

- 原始論文／技術報告　[TimeH2O: A Foundation Model for Time Series Forecasting](https://arxiv.org/abs/2612.13597)
- 模型卡與推論套件範例　[huggingface.co/h2oai/timeh2o-v1](https://huggingface.co/h2oai/timeh2o-v1)

[![TimeH2O · v1 architecture](../diagrams/timeh2o.svg)](../diagrams/timeh2o.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Covariate adapter。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一段長歷史能提供多個起點和不同提前量的預測監督。 |
| 限制 | 若把有重疊的預測窗當成獨立樣本，誤差區間會顯得過窄。 |
| 建議驗證 | 改用間隔不重疊的起點，並以完整序列為單位重抽樣，比較不確定性估計。 |

## Python 最小實驗

在三個相鄰起點各監督四步。比較訓練標籤數與真正不同的時間戳數。

```bash
python timeseries/demo.py timeh2o
```

[定位到實作](../demo.py#L216)　·　[四組跨架構對照](../experiments.py)

```json
{
  "labels": 12,
  "unique": 6,
  "multiplicity": [
    1,
    2,
    3,
    3,
    2,
    1
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
