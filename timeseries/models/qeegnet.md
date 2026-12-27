# QEEGNet　·　如何讀出量子層的特徵

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](frontal.md)　·　[下一篇](museeeg.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 60　/　2024**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/qeegnet.svg)

從 EEGNet 卷積產生低維特徵，透過 Y 軸旋轉編碼、環形受控非閘與可訓練旋轉，量測各量子位元的 Z 期望值再接分類頭。

## 官方論文與程式

- IEEE SiPS　[QEEGNet: Quantum Machine Learning for Enhanced Electroencephalography Encoding](https://doi.org/10.1109/SiPS62058.2024.00035)
- 作者程式　[github.com/ChiShengChen/QuantumEEGNet](https://github.com/ChiShengChen/QuantumEEGNet)
- Chi-Sheng Chen　第一作者
- 延伸　[公開預印本](https://arxiv.org/abs/2407.19214)

[![QEEGNet architecture](../diagrams/qeegnet.svg)](../diagrams/qeegnet.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Trainable rotations。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 量測介面明確，可將相同輸入特徵送往不同深度的電路或傳統分類頭。 |
| 限制 | 受試者間改善方向不一致。驗證集最佳準確率、最終測試集成績與實機運算成本必須分開。 |
| 建議驗證 | 固定卷積骨幹，配對相同初始化和資料切分，比較參數相近的非線性層、無糾纏電路和完整電路。 |

## Python 最小實驗

用四維實振幅模擬兩量子位元。比較加入環形 CNOT 前後的 Z 期望值。

```bash
python timeseries/demo.py qeegnet
```

[定位到實作](../demo.py#L446)　·　[四組跨架構對照](../experiments.py)

```json
{
  "independent": [
    0.123284,
    0.884489
  ],
  "ring": [
    0.412819,
    0.59369
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
