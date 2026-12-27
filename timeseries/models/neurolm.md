# NeuroLM　·　同一時間的多個腦波詞元

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](cbramod.md)　·　[下一篇](brainomni.md)　·　[多模態角度](../../multimodal/models/neurolm.md)

**TS 32　/　2024**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/neurolm.svg)

先把 EEG 離散化，再做多通道自回歸學習與指令調整。這裡專看各通道片段的時間索引。

## 官方論文與程式

- 原始論文　[NeuroLM: A Universal Multi-task Foundation Model for Bridging the Gap between Language and EEG Signals](https://arxiv.org/abs/2409.00101)
- 作者程式　[github.com/935963004/NeuroLM](https://github.com/935963004/NeuroLM)

[![NeuroLM architecture](../diagrams/neurolm.svg)](../diagrams/neurolm.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Text tokens。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能以文字介面探索多種解碼任務，並保留每個時間格的通道資訊。 |
| 限制 | 若直接把展平後的詞元序號當時間，容易混淆同步和先後。 |
| 建議驗證 | 維持物理時間編號，改變通道排列，測試時序判讀與指令輸出是否穩定。 |

## Python 最小實驗

三通道同一時刻相鄰排列。計算展平位置與實際時刻兩種距離。

```bash
python timeseries/demo.py neurolm
```

[定位到實作](../demo.py#L248)　·　[四組跨架構對照](../experiments.py)

```json
[
  {
    "indices": [
      0,
      2
    ],
    "order_gap": 2,
    "time_gap": 0
  },
  {
    "indices": [
      2,
      3
    ],
    "order_gap": 1,
    "time_gap": 1
  }
]
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
