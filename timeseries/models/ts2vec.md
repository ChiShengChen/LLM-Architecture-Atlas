# TS2Vec　·　重疊視窗怎麼配對

[← 表示學習與切段](../README.md#features)　·　[綜述與證據](../review.md)　·　[下一篇](patchtst.md)

**TS 01　/　2021**　·　[影片筆記 00:00](../video/README.md)　·　[下載 SVG](../diagrams/ts2vec.svg)

同一段序列抽兩個有交集的視角，在對應時刻和不同池化尺度做對比學習。這是自監督表示學習的前導方法。

## 官方論文與程式

- 原始論文　[TS2Vec: Towards Universal Representation of Time Series](https://arxiv.org/abs/2106.10466)
- 作者程式　[github.com/zhihanyue/ts2vec](https://github.com/zhihanyue/ts2vec)

[![TS2Vec architecture](../diagrams/ts2vec.svg)](../diagrams/ts2vec.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Aligned timestamps。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一個編碼器可以輸出逐點、逐區間和整條序列的向量。 |
| 限制 | 若依裁切後的陣列索引配對，兩邊代表的原始時間可能不同。 |
| 建議驗證 | 固定原始序列，平移第二個視窗，比較依時間戳和依索引配對的相似度。 |

## Python 最小實驗

從兩個視窗取出共同時間戳，對照直接對齊陣列的錯配數。

```bash
python timeseries/demo.py ts2vec
```

[定位到實作](../demo.py#L39)　·　[四組跨架構對照](../experiments.py)

```json
{
  "shared": [
    2,
    3,
    4,
    5
  ],
  "index_errors": 6
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
