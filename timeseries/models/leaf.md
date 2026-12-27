# LEAF · v3　·　同一段腦波如何回答不同問題

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](luna.md)　·　[下一篇](eegjepa.md)　·　[多模態角度](../../multimodal/models/leaf.md)

**TS 36　/　2026**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/leaf.svg)

先學頻譜擾動與時間重建，再用任務指令調節查詢，與文字標籤比對。此頁依 2026 年第三版分析，第一版於 2025 年發表。

## 官方論文與程式

- 原始論文　[LEAF: Language-EEG Aligned Foundation Model for Brain-computer interfaces](https://arxiv.org/abs/2509.24302v3)
- 作者程式　[github.com/Jiang-Muyun/LEAF](https://github.com/Jiang-Muyun/LEAF)

[![LEAF · v3 architecture](../diagrams/leaf.svg)](../diagrams/leaf.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Task description。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可直接檢查文字條件是否協助跨任務轉移。 |
| 限制 | 若提示透露類別或資料集，純文字也有機會作答。 |
| 建議驗證 | 固定受試者，對照完整配對、純文字、純訊號、打亂試次配對與指令同義改寫。 |

## Python 最小實驗

固定兩個時間區域的特徵，只切換任務查詢讓注意力偏向不同區域。

```bash
python timeseries/demo.py leaf
```

[定位到實作](../demo.py#L270)　·　[四組跨架構對照](../experiments.py)

```json
{
  "early": 2.523188,
  "late": -0.523188
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
