# BrainOmni2　·　重排和缺少感測器的差別

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](mindeeg.md)　·　[多模態角度](../../multimodal/models/brainomni2.md)

**TS 39　/　2026**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/brainomni2.svg)

在每個時間位置加入固定查詢，與可見感測器共同做空間注意力。查詢保留下來，進入量化和遮罩時間學習。

## 官方論文與程式

- 原始論文　[A generalisable foundation model of human electrophysiology with a shared cortical representation](https://arxiv.org/abs/2612.34320)
- 官方專案頁，未見實作　[github.com/OpenTSLab/BrainOmni2](https://github.com/OpenTSLab/BrainOmni2)

[![BrainOmni2 architecture](../diagrams/brainomni2.svg)](../diagrams/brainomni2.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 32 learned queries。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可在輸出尺寸固定時單獨檢驗通道排列的不變性。 |
| 限制 | 重排不變性不能保證少一個導程時內容不變，也不保證潛在查詢等同真實腦源。 |
| 建議驗證 | 先同步換序訊號和座標，再只換標籤、最後移除通道，分別量測表示差異。 |

## Python 最小實驗

以通道位置作為注意力分數，比較同步換序、只換位置與移除通道。

```bash
python timeseries/demo.py brainomni2
```

[定位到實作](../demo.py#L291)　·　[四組跨架構對照](../experiments.py)

```json
{
  "original": 2.596296,
  "paired": 2.596296,
  "labels_only": 1.445876,
  "missing": -0.193176
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
