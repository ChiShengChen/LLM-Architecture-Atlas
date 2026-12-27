# TimesFM · original　·　輸入短段、輸出長段

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](lagllama.md)　·　[下一篇](chronos.md)

**TS 06　/　2023**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/timesfm.svg)

原論文的代表配置每讀 32 點形成一個輸入位置，輸出一次可涵蓋 128 點。超過單次長度時，把預測接回歷史。

## 官方論文與程式

- 原始論文／技術報告　[A decoder-only foundation model for time-series forecasting](https://arxiv.org/abs/2310.10688)
- 系列程式，原版見 v1　[github.com/google-research/timesfm](https://github.com/google-research/timesfm)

[![TimesFM · original architecture](../diagrams/timesfm.svg)](../diagrams/timesfm.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Append next block。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 長預測區間需要的自回歸輪數較少。 |
| 限制 | 跨區塊的誤差仍會回流，前一段偏移時下一段也會受影響。 |
| 建議驗證 | 分開量測每段起點與末端的誤差，檢查第 128 和 129 點附近的變化。 |

## Python 最小實驗

原版 32 點輸入片段。對照 128 或 32 點輸出時，預測 300 點要回圈幾次。

```bash
python timeseries/demo.py timesfm
```

[定位到實作](../demo.py#L71)　·　[四組跨架構對照](../experiments.py)

```json
{
  "input_patches": 16,
  "calls_128": 3,
  "calls_32": 10
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
