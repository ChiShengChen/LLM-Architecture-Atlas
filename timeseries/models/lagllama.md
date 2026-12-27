# Lag-Llama　·　延遲特徵與取樣頻率

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[下一篇](timesfm.md)

**TS 05　/　2023**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/lagllama.svg)

把多種歷史延遲值作為當前輸入，解碼器輸出機率分布，再沿取樣路徑逐步往前推。

## 官方論文與程式

- 原始論文／技術報告　[Lag-Llama: Towards Foundation Models for Probabilistic Time Series Forecasting](https://arxiv.org/abs/2310.08278)
- 作者程式　[github.com/time-series-foundation-models/lag-llama](https://github.com/time-series-foundation-models/lag-llama)

[![Lag-Llama architecture](../diagrams/lagllama.svg)](../diagrams/lagllama.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Lag calendar。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 季節性的參考點可以直接進入模型，重複取樣可以觀察路徑差異。 |
| 限制 | 同一個 lag 數字在小時和半小時資料中代表不同的真實時間。 |
| 建議驗證 | 先對齊相同物理週期，再比較按點數和按時間決定延遲的結果。 |

## Python 最小實驗

週期 24 小時的正弦波，對照兩種採樣下相同的延遲索引。

```bash
python timeseries/demo.py lagllama
```

[定位到實作](../demo.py#L63)　·　[四組跨架構對照](../experiments.py)

```json
{
  "hourly_24": 1.0,
  "half_hourly_24": -1.0,
  "half_hourly_48": 1.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
