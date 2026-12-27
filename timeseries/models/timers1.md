# Timer-S1　·　串行預測與稀疏專家

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](tirex.md)

**TS 15　/　2026**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/timers1.svg)

TimeMoE 和 TimeSTP 區塊分工，連續的預測位置可沿串行計算傳遞資訊。作者列出總參數 8.3B，每個詞元啟動 0.75B。

## 官方論文與程式

- 原始論文／技術報告　[Timer-S1: A Billion-Scale Time Series Foundation Model with Serial Scaling](https://arxiv.org/abs/2603.04791)
- 作者模型程式　[huggingface.co/thuml/Timer-S1](https://huggingface.co/thuml/Timer-S1/blob/main/modeling_TimerS1.py)
- [權重版本與模型規格](https://huggingface.co/thuml/Timer-S1)

[![Timer-S1 architecture](../diagrams/timers1.svg)](../diagrams/timers1.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 TimeSTP blocks。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 讓較遠的預測利用前面位置的計算，也可分開估算活躍參數與模型儲存量。 |
| 限制 | 啟動比例無法直接換算吞吐量，串行依賴和路由分布都會影響實測。 |
| 建議驗證 | 固定硬體與歷史長度，按預測長度列出首段延遲、峰值記憶體與整段耗時。 |

## Python 最小實驗

由原版上下文與片段長度計算詞元數，另看公布的啟動參數占比，不能直接換算延遲。

```bash
python timeseries/demo.py timers1
```

[定位到實作](../demo.py#L131)　·　[四組跨架構對照](../experiments.py)

```json
{
  "patches": 720,
  "active_fraction": 0.090361
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
