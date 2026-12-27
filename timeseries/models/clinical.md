# SleepFM · Clinical　·　從五秒訊號走到整夜表示

[← 跨訊號、光學脈波與睡眠](../README.md#bio)　·　[綜述與證據](../review.md)　·　[上一篇](sleepfm.md)　·　[下一篇](panluna.md)

**TS 55　/　2026**　·　[影片筆記 01:54](../video/README.md)　·　[下載 SVG](../diagrams/clinical.svg)

各通道每五秒先編為一個向量，透過空間注意力整合可變的通道集合，再建模時間序列。此處使用 Nature Medicine 版本與臨床版程式。

## 官方論文與程式

- 原始論文　[A multimodal sleep foundation model for disease prediction](https://www.nature.com/articles/s41591-025-04133-4)
- 臨床版程式　[github.com/zou-group/sleepfm-clinical](https://github.com/zou-group/sleepfm-clinical)

[![SleepFM · Clinical architecture](../diagrams/clinical.svg)](../diagrams/clinical.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Variable channels。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可在通道配置不一致時對照多種睡眠紀錄。 |
| 限制 | 設備和可用通道組合本身可能指出資料來源，跨中心表現需要另測。 |
| 建議驗證 | 保留同一通道子集做跨院區留出，再比較使用全部通道時的差距。 |

## Python 最小實驗

以 8 小時整夜、128 Hz 及無重疊的 5 秒切窗，估算單一通道的資料量。

```bash
python timeseries/demo.py clinical
```

[定位到實作](../demo.py#L406)　·　[四組跨架構對照](../experiments.py)

```json
{
  "samples": 3686400,
  "samples_per_block": 640,
  "blocks": 5760,
  "embedding_width": 128
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
