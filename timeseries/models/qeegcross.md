# QEEGNet · transfer　·　換任務後還有一致的增益嗎

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](psychogundam.md)　·　[下一篇](qmcl.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 63　/　2025**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/qeegcross.svg)

延伸 QEEGNet 到 BCIC-IV-2a、2b、KaggleERN 與 PhysioP300。各資料集依自己的規則訓練和測試，對照傳統 EEGNet 與混合式編碼器。

## 官方論文與程式

- Journal of Signal Processing Systems　[Exploring the Potential of QEEGNet for Cross-Task and Cross-Dataset Electroencephalography Encoding with Quantum Machine Learning](https://doi.org/10.1007/s11265-025-01979-2)
- 原版架構庫，未確認包含四套評估　[github.com/ChiShengChen/QuantumEEGNet](https://github.com/ChiShengChen/QuantumEEGNet)
- Chi-Sheng Chen　第一作者
- 延伸　[預印本表 2 與表 3](https://arxiv.org/abs/2503.00080v1)

[![QEEGNet · transfer architecture](../diagrams/qeegcross.svg)](../diagrams/qeegcross.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Protocol by dataset。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 將同一設計置於動作想像、錯誤相關與事件相關訊號，能發現只在部分任務出現的改善。 |
| 限制 | 各任務分別訓練，不能據此宣稱單一凍結權重在四套資料上零樣本泛化。不同指標也可能給出相反方向。 |
| 建議驗證 | 每個任務用同樣的兩個模型配對重跑，先看受試者差值，再比較不同任務的效果方向，另列未調參的新任務。 |

## Python 最小實驗

合成三任務的兩模型準確率。平均提升是否代表每個任務都進步？

```bash
python timeseries/demo.py qeegcross
```

[定位到實作](../demo.py#L487)　·　[四組跨架構對照](../experiments.py)

```json
{
  "delta_pp": [
    8.0,
    -4.0,
    1.0
  ],
  "average_pp": 1.666667,
  "all_improved": false
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
