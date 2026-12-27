# ECGFounder　·　有監督預訓練可以當基礎模型嗎

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](ecgfm.md)　·　[下一篇](ecgjepa.md)

**TS 44　/　2024**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/ecgfounder.svg)

作者以逾千萬筆心電圖及 150 類標註進行預訓練，並研究單導程等輸入條件。這裡將其列為可遷移的監督式對照。

## 官方論文與程式

- 原始論文　[An Electrocardiogram Foundation Model Built on over 10 Million Recordings with External Evaluation across Multiple Domains](https://arxiv.org/abs/2410.04133)
- 作者程式　[github.com/PKUDigitalHealth/ECGFounder](https://github.com/PKUDigitalHealth/ECGFounder)
- 延伸　[模型卡與使用方式](https://huggingface.co/PKUDigitalHealth/ECGFounder)

[![ECGFounder architecture](../diagrams/ecgfounder.svg)](../diagrams/ecgfounder.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Expert annotations。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能測試已有專業標註是否在相近任務中比無標註預訓練更有用。 |
| 限制 | 源端和目標端若共享標籤定義，結果不能直接代表未見概念的轉移。 |
| 建議驗證 | 先公布兩邊的標籤交集，再按重疊、相近和全新類別分層評估。 |

## Python 最小實驗

兩個標記可同時成立。比較獨立 sigmoid 與互斥 softmax 的輸出。

```bash
python timeseries/demo.py ecgfounder
```

[定位到實作](../demo.py#L324)　·　[四組跨架構對照](../experiments.py)

```json
{
  "independent": [
    0.952574,
    0.952574,
    0.119203
  ],
  "exclusive": [
    0.498321,
    0.498321,
    0.003358
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
