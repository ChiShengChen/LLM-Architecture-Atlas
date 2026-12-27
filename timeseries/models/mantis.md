# Mantis　·　合成預訓練能保留什麼

[← 表示學習與切段](../README.md#features)　·　[綜述與證據](../review.md)　·　[上一篇](moment.md)

**TS 04　/　2025**　·　[影片筆記 00:00](../video/README.md)　·　[下載 SVG](../diagrams/mantis.svg)

以合成序列做對比學習，測試時可讀取中間層並融合多個表示，再以有標籤的下游資料訓練分類器。

## 官方論文與程式

- 原始論文　[Mantis: Lightweight Foundation Model for Time Series Classification](https://arxiv.org/abs/2502.15637)
- 作者程式　[github.com/vfeofanov/mantis](https://github.com/vfeofanov/mantis)

[![Mantis architecture](../diagrams/mantis.svg)](../diagrams/mantis.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Augmented views。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可拆開研究預訓練分布、特徵層與分類頭各自的貢獻。 |
| 限制 | 若增強把決定類別的振幅或相位洗掉，後續分類頭很難復原。 |
| 建議驗證 | 使用類別僅由絕對振幅決定的任務，並排比較正規化前後的凍結特徵。 |

## Python 最小實驗

若增強把振幅視為可忽略，兩個不同振幅的樣本會多接近？比較餘弦與距離。

```bash
python timeseries/demo.py mantis
```

[定位到實作](../demo.py#L57)　·　[四組跨架構對照](../experiments.py)

```json
{
  "distance": 4.242641,
  "cosine": 1.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
