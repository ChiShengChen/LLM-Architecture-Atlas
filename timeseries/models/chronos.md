# Chronos · T5　·　把連續值變成字典索引

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](timesfm.md)　·　[下一篇](timer.md)

**TS 07　/　2024**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/chronos.svg)

用歷史絕對值的平均尺度處理數值，再把觀測量化成有限詞彙。模型以類別機率取樣，最後換回原單位。

## 官方論文與程式

- 原始論文／技術報告　[Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815)
- 作者程式　[github.com/amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting)

[![Chronos · T5 architecture](../diagrams/chronos.svg)](../diagrams/chronos.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Sample previous ID。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 不必預設單一連續分布，可直接觀察多個未來樣本。 |
| 限制 | 量化邊界會合併不同數值，極端值還會被壓到最外側區間。 |
| 建議驗證 | 固定歷史尺度，改變離群值強度，逐一記錄飽和比例與反量化誤差。 |

## Python 最小實驗

依歷史絕對值均值縮放，用五個等距中心示範量化、還原與飽和。

```bash
python timeseries/demo.py chronos
```

[定位到實作](../demo.py#L76)　·　[四組跨架構對照](../experiments.py)

```json
{
  "raw": [
    0.4,
    2.2,
    8,
    13
  ],
  "ids": [
    2,
    3,
    4,
    4
  ],
  "restored": [
    0,
    2,
    4,
    4
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
