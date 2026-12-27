[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](neurolm.md)　·　[同主題下一篇](medgemma15.md)　·　[時間序列角度](../../timeseries/models/brainomni.md)

# BrainOmni

MM 34　·　2025　·　生醫圖像與電生理

以感測器位置、方向與類型協助編碼腦訊號，建立跨 EEG 和 MEG 的離散預訓練表示。

## 原始資料與程式

- 作者論文／報告　[BrainOmni: A Brain Foundation Model for Unified EEG and MEG Signals](https://arxiv.org/abs/2505.18185)
- 作者程式　[OpenTSLab/BrainOmni](https://github.com/OpenTSLab/BrainOmni)

[![BrainOmni · Sensor-aware features · Neural representation](../diagrams/brainomni.svg)](../diagrams/brainomni.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　提供跨裝置研究的共同表示，可直接對照感測器資訊的價值。
- **限制**　感測器描述若跟院區或任務高度相關，模型可能藉此辨認資料集。
- **建議對照**　訊號不動，分別打亂感測器描述與同步重排訊號和描述，觀察跨設備表現。

## Python 小實驗

用座標加權整合人造導程。同步重排導程與位置保留讀值，僅顛倒位置會破壞配對。

```bash
python multimodal/demo.py brainomni
```

[查看 brainomni() 原始碼](../demo.py#L309)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "base": -1.1,
  "joint": -1.1,
  "wrong": 1.1
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
