# REVE　·　三個位置座標加一個時間座標

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](brainomni.md)　·　[下一篇](luna.md)

**TS 34　/　2025**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/reve.svg)

以電極三維位置和片段時間構成位置描述，搭配遮罩自編碼器支援不同排列與紀錄長度。

## 官方論文與程式

- 原始論文　[REVE: A Foundation Model for EEG -- Adapting to Any Setup with Large-Scale Pretraining on 25,000 Subjects](https://arxiv.org/abs/2510.21585)
- 作者程式　[github.com/elouayas/reve_eeg](https://github.com/elouayas/reve_eeg)

[![REVE architecture](../diagrams/reve.svg)](../diagrams/reve.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 3-D space + time。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 有機會在訓練時未出現的佈局重用表示。 |
| 限制 | 座標估計誤差與參考電極改變仍可能影響結果。 |
| 建議驗證 | 由小到大加入座標擾動，另外測重參考，避免把兩種影響混在一起。 |

## Python 最小實驗

把三維位置與時間拼接後，若未處理單位，公尺改成公分會怎樣？

```bash
python timeseries/demo.py reve
```

[定位到實作](../demo.py#L260)　·　[四組跨架構對照](../experiments.py)

```json
{
  "meters": 0.509902,
  "cm": 10.012492
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
