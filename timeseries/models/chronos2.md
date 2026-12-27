# Chronos-2　·　哪些序列可以互相參考

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](toto.md)　·　[下一篇](toto2.md)

**TS 22　/　2025**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/chronos2.svg)

把同一任務的目標和共變量放入同一群組，在時間與群組方向交換資訊。官方比較表列出 8,192 點上下文和 21 個分位數。

## 官方論文與程式

- 原始論文／技術報告　[Chronos-2: From Univariate to Universal Forecasting](https://arxiv.org/abs/2510.15821)
- 作者程式　[github.com/amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting)
- [權重版本與模型規格](https://huggingface.co/amazon/chronos-2)

[![Chronos-2 architecture](../diagrams/chronos2.svg)](../diagrams/chronos2.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Group boundary。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 共變量和多個相關目標可放在同一次預測中。 |
| 限制 | 群組欄位定義錯誤，會讓本該互相獨立的任務交換資訊。 |
| 建議驗證 | 只改另一個群組的值，確認本組輸出不動，再把兩組併為一組觀察差異。 |

## Python 最小實驗

只改變另一群的數值。讓第一條序列讀取同群平均，並對照取消分群。

```bash
python timeseries/demo.py chronos2
```

[定位到實作](../demo.py#L178)　·　[四組跨架構對照](../experiments.py)

```json
{
  "grouped": [
    2,
    2
  ],
  "pooled": [
    2.666667,
    134.666667
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
