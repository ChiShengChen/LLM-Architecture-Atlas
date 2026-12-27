# xECG　·　循環表示要怎麼公平比較

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](heartlang.md)　·　[下一篇](clef.md)

**TS 48　/　2025**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/xecg.svg)

採用 xLSTM 和 SimDINOv2 自監督訓練，配合 BenchECG 進行多任務評估。

## 官方論文與程式

- 原始論文　[BenchECG and xECG: a benchmark and baseline for ECG foundation models](https://arxiv.org/abs/2509.10151)
- 模型與基準程式　[github.com/dlaskalab/bench-xecg](https://github.com/dlaskalab/bench-xecg)

[![xECG architecture](../diagrams/xecg.svg)](../diagrams/xecg.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Teacher and student。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以在相同任務裡對照循環式與注意力式骨幹，另測不同標註量。 |
| 限制 | 完整微調時分類頭與骨幹都改變，不能把差距全部歸因於初始特徵。 |
| 建議驗證 | 固定資料切分與搜尋預算，依次比較凍結線性頭、非線性頭與全模型微調。 |

## Python 最小實驗

在固定二維表示上做異或分類。窮舉小整數線性頭，再加入一項交互作用。

```bash
python timeseries/demo.py xecg
```

[定位到實作](../demo.py#L359)　·　[四組跨架構對照](../experiments.py)

```json
{
  "linear_grid": 0.75,
  "interaction": 1
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
