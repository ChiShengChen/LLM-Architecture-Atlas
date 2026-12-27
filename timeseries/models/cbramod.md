# CBraMod　·　為什麼拆開時間和空間

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](eegpt.md)　·　[下一篇](neurolm.md)

**TS 31　/　2024**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/cbramod.svg)

平行注意力分別沿通道與時間方向運算，非對稱條件位置編碼補充兩個軸的差異。

## 官方論文與程式

- 原始論文　[CBraMod: A Criss-Cross Brain Foundation Model for EEG Decoding](https://arxiv.org/abs/2412.07236)
- 作者程式　[github.com/wjq-learning/CBraMod](https://github.com/wjq-learning/CBraMod)

[![CBraMod architecture](../diagrams/cbramod.svg)](../diagrams/cbramod.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Time and electrode。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 軸向分解讓每個位置只需直接比對同通道或同時間的資訊。 |
| 限制 | 跨通道又跨時間的關係需要經過中間位置，單層不一定能直接取得。 |
| 建議驗證 | 造一個延遲數段才出現在另一通道的事件，對照單層、多層和全注意力。 |

## Python 最小實驗

19 電極乘 30 個片段。逐軸各算一張注意力圖，對照一張完全展平的圖。

```bash
python timeseries/demo.py cbramod
```

[定位到實作](../demo.py#L242)　·　[四組跨架構對照](../experiments.py)

```json
{
  "full": 324900,
  "by_axis": 27930,
  "tokens": 570
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
