# Tiny Time Mixers　·　輕量模型如何區分解析度

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](timer.md)　·　[下一篇](bolt.md)

**TS 09　/　2024**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/ttm.svg)

以混合層交換片段與特徵資訊，透過多解析度取樣、自適應分段和解析度前綴支援不同頻率的預訓練。

## 官方論文與程式

- 原始論文　[Tiny Time Mixers (TTMs): Fast Pre-trained Models for Enhanced Zero/Few-Shot Forecasting of Multivariate Time Series](https://arxiv.org/abs/2401.03955)
- 作者程式　[github.com/ibm-granite/granite-tsfm](https://github.com/ibm-granite/granite-tsfm)

[![Tiny Time Mixers architecture](../diagrams/ttm.svg)](../diagrams/ttm.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Resolution prefix。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 便於在有限運算預算下比較零樣本和少量微調。 |
| 限制 | 不同檢查點的輸入窗與預測長度有別，挑錯版本會改變比較基準。 |
| 建議驗證 | 對同一訊號以分鐘與小時取樣，對齊物理跨度後再選對應的檢查點。 |

## Python 最小實驗

同樣的 24 點視窗，檢查解析度提示能區分的實際時間跨度，按 24 個採樣區間計。

```bash
python timeseries/demo.py ttm
```

[定位到實作](../demo.py#L92)　·　[四組跨架構對照](../experiments.py)

```json
{
  "step_1min_hours": 0.4,
  "step_15min_hours": 6.0,
  "step_60min_hours": 24.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
