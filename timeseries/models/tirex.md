# TiRex　·　怎麼記住遠端線索

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](sundial.md)　·　[下一篇](timers1.md)

**TS 14　/　2025**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/tirex.svg)

用 xLSTM 保持可更新的狀態，並在訓練使用 CPM 遮罩策略，鼓勵模型在拉長預測距離時維持狀態追蹤。

## 官方論文與程式

- 原始論文／技術報告　[TiRex: Zero-Shot Forecasting Across Long and Short Horizons with Enhanced In-Context Learning](https://arxiv.org/abs/2505.23719)
- 作者程式　[github.com/NX-AI/tirex](https://github.com/NX-AI/tirex)

[![TiRex architecture](../diagrams/tirex.svg)](../diagrams/tirex.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Recurrent state。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 提供比較循環記憶與注意力歷史讀取的具體案例。 |
| 限制 | 壓入狀態的資訊未必都能讀回，固定長度狀態也可能遺忘早期事件。 |
| 建議驗證 | 在同一訊號開頭插入一個脈衝，逐步拉遠要用到它的位置，畫出記憶曲線。 |

## Python 最小實驗

只保留一個遞迴記憶值。比較不同固定遺忘閘下，第一個脈衝在 50 步後的殘留。

```bash
python timeseries/demo.py tirex
```

[定位到實作](../demo.py#L126)　·　[四組跨架構對照](../experiments.py)

```json
{
  "0.8": 1.4e-05,
  "0.95": 0.076945,
  "0.99": 0.605006
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
