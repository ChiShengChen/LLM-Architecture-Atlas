# PanLUNA　·　跨感測器時，同名通道夠嗎

[← 跨訊號、光學脈波與睡眠](../README.md#bio)　·　[綜述與證據](../review.md)　·　[上一篇](clinical.md)

**TS 56　/　2026**　·　[影片筆記 01:54](../video/README.md)　·　[下載 SVG](../diagrams/panluna.svg)

延伸 LUNA 的通道整合方式，加入感測器類別表示，讓不同模態可以在共享查詢中提早互動。

## 官方論文與程式

- 原始論文　[PanLUNA: An Efficient and Robust Query-Unified Multimodal Model for Edge Biosignal Intelligence](https://arxiv.org/abs/2604.04297)
- 作者共用專案　[github.com/pulp-bio/BioFoundation](https://github.com/pulp-bio/BioFoundation)

[![PanLUNA architecture](../diagrams/panluna.svg)](../diagrams/panluna.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Sensor-type embeddings。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可在同一網路裡研究不同模態組合和缺少感測器時的表現。 |
| 限制 | 正確的類型和同步關係仍需外部提供，缺失某一模態也可能和類別相關。 |
| 建議驗證 | 分別移除一整種模態和相同數量的隨機通道，再補上只看缺失樣式的基線。 |

## Python 最小實驗

用感測器類型決定注意力分數。比較去掉一種訊號與保留空白占位的差異。

```bash
python timeseries/demo.py panluna
```

[定位到實作](../demo.py#L412)　·　[四組跨架構對照](../experiments.py)

```json
{
  "all_sensors": 2.57521,
  "removed": 1.731059,
  "zero_filled": 0.579488
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
