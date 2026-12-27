# SPD Token Transformer　·　一個共變異數詞元留下什麼

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](eegtextcn.md)　·　[下一篇](actsnet2.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 67　/　2026**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/spdeeg.svg)

對每個頻帶建立空間共變異數，以原矩陣、矩陣對數或矩陣平方根的上三角建立詞元。其後共用線性投影、位置編碼、Transformer、平均池化和分類頭。

## 官方論文與程式

- 預印本　[A Unified SPD Token Transformer Framework for EEG Classification: Systematic Comparison of Geometric Embeddings](https://arxiv.org/abs/2601.21521v1)
- 官方程式　未查到該篇公開程式。本頁附獨立撰寫的教學實驗。
- Chi-Sheng Chen　第一作者

[![SPD Token Transformer architecture](../diagrams/spdeeg.svg)](../diagrams/spdeeg.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Log / root / identity。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能固定後端，只交換幾何嵌入或頻帶數，對照前端表示影響。 |
| 限制 | 已分頻的單一窗內，所有通道同步打亂時間不改變空間共變異數。秩不足時還需要正則化。 |
| 建議驗證 | 分別在濾波前後同步重排時間，對照原波形與共變異數。令一個詞元和三個詞元的模型共用頻帶與切分，再拆出注意力的貢獻。 |

## Python 最小實驗

在同一窗內同步打亂三個通道的時間點。量測波形距離和共變異數的變化。

```bash
python timeseries/demo.py spdeeg
```

[定位到實作](../demo.py#L527)　·　[四組跨架構對照](../experiments.py)

```json
{
  "waveform_l2": 7.874008,
  "max_row_l2": 0.0,
  "cov": [
    [
      1.714286,
      0.857143,
      -0.571429
    ],
    [
      0.857143,
      1.428571,
      0.142857
    ],
    [
      -0.571429,
      0.142857,
      0.982143
    ]
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
