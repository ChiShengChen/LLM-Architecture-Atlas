# Sundial　·　讓下一段有多種可能

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](timesfm25.md)　·　[下一篇](tirex.md)

**TS 13　/　2025**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/sundial.svg)

以前文為條件，透過流匹配學習把隨機起點送到未來片段的速度場，再進行數值積分取樣。

## 官方論文與程式

- 原始論文　[Sundial: A Family of Highly Capable Time Series Foundation Models](https://arxiv.org/abs/2502.00816)
- 作者程式　[github.com/thuml/Sundial](https://github.com/thuml/Sundial)

[![Sundial architecture](../diagrams/sundial.svg)](../diagrams/sundial.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Noise and flow time。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以表達多種未來形狀，無須先把數值切成字典。 |
| 限制 | 積分步數和樣本數都會影響時間與尾端分位數的穩定性。 |
| 建議驗證 | 分別固定取樣數與積分步數做兩輪實驗，回報延遲和機率預測誤差。 |

## Python 最小實驗

固定兩個起點，用歐拉法積分玩具速度場 v(x)=2−x，觀察步數影響。

```bash
python timeseries/demo.py sundial
```

[定位到實作](../demo.py#L117)　·　[四組跨架構對照](../experiments.py)

```json
{
  "1": [
    2.0,
    2.0
  ],
  "4": [
    1.050781,
    1.683594
  ],
  "32": [
    0.913834,
    1.637945
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
