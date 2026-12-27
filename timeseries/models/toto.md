# Toto 1.0　·　監控資料的尖峰和跨指標關係

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](moirai2.md)　·　[下一篇](chronos2.md)

**TS 21　/　2025**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/toto.svg)

將時間方向和變量方向的注意力分配到不同區塊，並用 Student-t 混合分布描述未來。

## 官方論文與程式

- 原始論文／技術報告　[This Time is Different: An Observability Perspective on Time Series Foundation Models](https://arxiv.org/abs/2505.14766)
- 作者程式　[github.com/DataDog/toto](https://github.com/DataDog/toto)
- [權重版本與模型規格](https://huggingface.co/Datadog/Toto-Open-Base-1.0)

[![Toto 1.0 architecture](../diagrams/toto.svg)](../diagrams/toto.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Axis factorization。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同時保留多項監控指標的關聯以及重尾變化。 |
| 限制 | 尖峰出現的共同原因可能是告警規則或同時重啟，遷移到其他系統時關聯會變。 |
| 建議驗證 | 固定單一指標歷史，輪流加入同服務和不相關服務的指標做負對照。 |

## Python 最小實驗

兩個零均值 Student-t 成分，固定尺度 1。少量厚尾成分如何改變總變異？

```bash
python timeseries/demo.py toto
```

[定位到實作](../demo.py#L171)　·　[四組跨架構對照](../experiments.py)

```json
{
  "light": 1.071429,
  "mixture": 1.264286
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
