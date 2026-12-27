# SleepFM · ICML　·　同時記錄怎麼當作監督

[← 跨訊號、光學脈波與睡眠](../README.md#bio)　·　[綜述與證據](../review.md)　·　[上一篇](papagei.md)　·　[下一篇](clinical.md)

**TS 54　/　2024**　·　[影片筆記 01:54](../video/README.md)　·　[下載 SVG](../diagrams/sleepfm.svg)

比較一個模態與其餘模態的綜合表示，讓同時段的腦活動、心電和呼吸在共同空間接近。此頁為 2024 年版本。

## 官方論文與程式

- 原始論文　[SleepFM: Multi-modal Representation Learning for Sleep Across Brain Activity, ECG and Respiratory Signals](https://arxiv.org/abs/2405.17766)
- 作者程式　[github.com/rthapa84/sleepfm-codebase](https://github.com/rthapa84/sleepfm-codebase)

[![SleepFM · ICML architecture](../diagrams/sleepfm.svg)](../diagrams/sleepfm.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Other streams。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可直接用跨模態時間檢索檢查不同感官的一致性。 |
| 限制 | 共同的睡眠階段或整夜趨勢就可能使檢索變容易，未必學到精細同步。 |
| 建議驗證 | 同一夜、同一階段抽取鄰近負例，再和跨人的負例比較。 |

## Python 最小實驗

留出一種訊號，和其餘兩種的平均向量比對，再將其中一條換成其他時間。

```bash
python timeseries/demo.py sleepfm
```

[定位到實作](../demo.py#L399)　·　[四組跨架構對照](../experiments.py)

```json
{
  "aligned": 1.0,
  "shifted": 0.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
