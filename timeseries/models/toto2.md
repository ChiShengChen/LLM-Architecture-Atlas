# Toto 2.0　·　單次解碼和分塊解碼

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](chronos2.md)　·　[下一篇](timesfm3.md)

**TS 23　/　2026**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/toto2.svg)

延續時間和變量注意力分工，以分位數頭提供機率預測。官方介面可用單次前向或指定區塊長度解碼。

## 官方論文與程式

- 原始論文／技術報告　[Toto 2.0: Time Series Forecasting Enters the Scaling Era](https://arxiv.org/abs/2605.20119)
- 作者程式　[github.com/DataDog/toto](https://github.com/DataDog/toto)

[![Toto 2.0 architecture](../diagrams/toto2.svg)](../diagrams/toto2.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Decode block size。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可在同一版本下測短期延遲與長期穩定性。 |
| 限制 | 解碼設定改變預測回填次數，只對照模型名稱會漏掉這個變因。 |
| 建議驗證 | 固定同一歷史，分別以單次和多次回填預測相同長度，檢查區塊邊界。 |

## Python 最小實驗

預測 768 步，調整解碼區塊長度。每多一次回填就多一個預測接縫。

```bash
python timeseries/demo.py toto2
```

[定位到實作](../demo.py#L186)　·　[四組跨架構對照](../experiments.py)

```json
{
  "96": {
    "calls": 8,
    "joins": 7
  },
  "256": {
    "calls": 3,
    "joins": 2
  },
  "768": {
    "calls": 1,
    "joins": 0
  }
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
