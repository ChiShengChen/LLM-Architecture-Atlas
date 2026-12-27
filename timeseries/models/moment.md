# MOMENT　·　重建誤差代表什麼

[← 表示學習與切段](../README.md#features)　·　[綜述與證據](../review.md)　·　[上一篇](patchtst.md)　·　[下一篇](mantis.md)

**TS 03　/　2024**　·　[影片筆記 00:00](../video/README.md)　·　[下載 SVG](../diagrams/moment.svg)

將序列正規化後分段，以遮罩片段重建學共用表示。下游可改接預測頭或直接讀特徵。

## 官方論文與程式

- 原始論文　[MOMENT: A Family of Open Time-series Foundation Models](https://arxiv.org/abs/2402.03885)
- 作者程式　[github.com/moment-timeseries-foundation-model/moment](https://github.com/moment-timeseries-foundation-model/moment)

[![MOMENT architecture](../diagrams/moment.svg)](../diagrams/moment.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Visible patches。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一個底座能作缺值補回、異常評分與分類的可比較起點。 |
| 限制 | 以異常分數為例，少見但規律的事件可能很好重建，雜訊則可能產生高誤差。 |
| 建議驗證 | 控制缺失比例，分開遮連續區間和隨機散點，另列長缺口中央的誤差。 |

## Python 最小實驗

遮住等差序列中間的 3，用雙向插值和只能看左邊的持平預測比較。

```bash
python timeseries/demo.py moment
```

[定位到實作](../demo.py#L51)　·　[四組跨架構對照](../experiments.py)

```json
{
  "interpolation_error": 0.0,
  "last_value_error": 1
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
