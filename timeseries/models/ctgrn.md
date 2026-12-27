# CTNet + GRN　·　動態增益真的有幫助嗎

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](actsnet2.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 69　/　2026**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/ctgrn.svg)

在 CTNet 的卷積輸出和位置編碼之間，依每次試驗的特徵通道範數調整增益。仿射對照也增加 32 個參數，兩版都從恆等映射開始。

## 官方論文與程式

- 預印本　[Global Response Normalization in CTNet for Cross-Session Motor Imagery EEG](https://arxiv.org/abs/2611.39636)
- 官方程式　未確認論文所列封存碼的公開網址。本頁附獨立撰寫的教學實驗。
- Chi-Sheng Chen　第一作者
- 延伸　[CTNet 原作者基線。GRN 改版另見本篇示範](https://github.com/snailpt/CTNet)

[![CTNet + GRN architecture](../diagrams/ctgrn.svg)](../diagrams/ctgrn.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 32 added parameters。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 相同資料次序、初始化和隨機種子，配合等參數對照，可單獨研究逐試次增益。 |
| 限制 | 兩套跨場次試驗的差值區間均含零。每人分別訓練，無法直接推論換一位新受試者的效果。 |
| 建議驗證 | 凍結相同權重，以訓練集平均反應取代逐試次反應，分開統計特徵誤差、分類翻轉與逐人準確率。 |

## Python 最小實驗

固定兩個通道及增益，比較恆等初始化、逐試次正規化和等參數仿射層。

```bash
python timeseries/demo.py ctgrn
```

[定位到實作](../demo.py#L551)　·　[四組跨架構對照](../experiments.py)

```json
{
  "identity": [
    [
      3.0,
      0.0
    ],
    [
      4.0,
      1.0
    ]
  ],
  "grn": [
    [
      3.5,
      0.0
    ],
    [
      4.666666,
      1.033333
    ]
  ],
  "affine": [
    [
      3.3,
      0.0
    ],
    [
      4.4,
      1.1
    ]
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
