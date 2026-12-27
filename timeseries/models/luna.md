# LUNA　·　先把可變導程讀成固定寬度

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](reve.md)　·　[下一篇](leaf.md)

**TS 35　/　2025**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/luna.svg)

交叉注意力先用可學習的查詢整理電極集合，再讓時間 Transformer 只看整理後的潛在表示。

## 官方論文與程式

- 原始論文　[LUNA: Efficient and Topology-Agnostic Foundation Model for EEG Signal Analysis](https://arxiv.org/abs/2510.22257)
- 作者共用專案　[github.com/pulp-bio/BioFoundation](https://github.com/pulp-bio/BioFoundation)

[![LUNA architecture](../diagrams/luna.svg)](../diagrams/luna.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Channel unification。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 時間骨幹的輸入尺寸較不受電極數變動影響。 |
| 限制 | 壓縮會讓局部訊號競爭有限查詢，前段讀取成本仍隨電極數增加。 |
| 建議驗證 | 固定查詢數，逐步增加不相關電極，觀察原本有訊號的區域被分到多少權重。 |

## Python 最小實驗

同一個查詢讀一條高分訊號。新加的低分通道會分走多少權重？

```bash
python timeseries/demo.py luna
```

[定位到實作](../demo.py#L265)　·　[四組跨架構對照](../experiments.py)

```json
{
  "2": 0.952574,
  "8": 0.741559,
  "64": 0.241745
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
