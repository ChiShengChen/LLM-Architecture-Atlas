# BrainOmni　·　電極和磁感測器有何不同

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](neurolm.md)　·　[下一篇](reve.md)　·　[多模態角度](../../multimodal/models/brainomni.md)

**TS 33　/　2025**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/brainomni.svg)

在訊號之外將感測器的位置、方向和類型送入編碼器，用離散表示銜接跨模態預訓練。

## 官方論文與程式

- 原始論文　[BrainOmni: A Brain Foundation Model for Unified EEG and MEG Signals](https://arxiv.org/abs/2505.18185)
- 作者程式　[github.com/OpenTSLab/BrainOmni](https://github.com/OpenTSLab/BrainOmni)

[![BrainOmni architecture](../diagrams/brainomni.svg)](../diagrams/brainomni.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Position / axis / type。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可用相同任務測試幾何資訊能否解釋跨設備落差。 |
| 限制 | 不同座標系與方向慣例若未轉換，模型可能把同一位置當成不同來源。 |
| 建議驗證 | 對同一筆資料分別做座標單位錯置、方向顛倒與一致座標轉換。 |

## Python 最小實驗

固定位置，將方向向量反轉。用點積顯示方向性讀數的符號差異。

```bash
python timeseries/demo.py brainomni
```

[定位到實作](../demo.py#L254)　·　[四組跨架構對照](../experiments.py)

```json
[
  1,
  -1
]
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
