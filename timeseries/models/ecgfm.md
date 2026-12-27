# ECG-FM　·　遮罩和對比能否互補

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](stmem.md)　·　[下一篇](ecgfounder.md)

**TS 43　/　2024**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/ecgfm.svg)

同時使用連續訊號遮罩、心電增強與片段對比目標。關鍵是哪些訊息在增強後應該保持相同。

## 官方論文與程式

- 原始論文　[ECG-FM: An Open Electrocardiogram Foundation Model](https://arxiv.org/abs/2408.05178)
- 作者程式　[github.com/bowang-lab/ecg-fm](https://github.com/bowang-lab/ecg-fm)

[![ECG-FM architecture](../diagrams/ecgfm.svg)](../diagrams/ecgfm.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Augmented segments。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可抽出同一個底座來比較凍結特徵、線性探針與微調。 |
| 限制 | 若增強改變了本來需要辨認的形狀，對比學習可能把差異當作雜訊。 |
| 建議驗證 | 固定任務頭，比較振幅縮放、導程移除與時間伸縮後的表示穩定性。 |

## Python 最小實驗

以同一波形做增益與移位增強，比較逐點餘弦。

```bash
python timeseries/demo.py ecgfm
```

[定位到實作](../demo.py#L318)　·　[四組跨架構對照](../experiments.py)

```json
{
  "gain": 1.0,
  "shift": 0.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
