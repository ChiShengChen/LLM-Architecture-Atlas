# LaBraM　·　頻譜重建如何變成分類問題

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](bendr.md)　·　[下一篇](eegpt.md)

**TS 29　/　2024**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/labram.svg)

先用向量量化的神經頻譜預測學離散碼，再讓遮罩模型預測缺少區塊的碼字。兩階段的監督目標不同。

## 官方論文與程式

- 原始論文　[Large Brain Model for Learning Generic Representations with Tremendous EEG Data in BCI](https://arxiv.org/abs/2405.18765)
- 作者程式　[github.com/935963004/LaBraM](https://github.com/935963004/LaBraM)

[![LaBraM architecture](../diagrams/labram.svg)](../diagrams/labram.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Spectrum recovery。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可分別追蹤碼本和時序模型，適合研究跨來源資料是否共用詞彙。 |
| 限制 | 訊號差異一旦在量化時被合併，下游任務未必能還原。 |
| 建議驗證 | 固定碼本，在不同設備量測碼字使用熵、重建誤差與線性分類成績。 |

## Python 最小實驗

兩個相位不同的波。只把基頻振幅量化成碼時，會失去什麼？

```bash
python timeseries/demo.py labram
```

[定位到實作](../demo.py#L227)　·　[四組跨架構對照](../experiments.py)

```json
{
  "codes": [
    2,
    2
  ],
  "waveform_distance": 2.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
