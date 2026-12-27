# Psycho Gundam　·　離線分類離連續控制有多遠

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](museeeg.md)　·　[下一篇](qeegcross.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 62　/　2024**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/psychogundam.svg)

研究比較直接處理訊號和將腦波顯示畫面視為圖像的途徑。圖解取後者，使用預訓練 ViT 將試次對應至五種控制命令。

## 官方論文與程式

- 預印本　[Psycho Gundam: Electroencephalography based real-time robotic control system with deep learning](https://arxiv.org/abs/2411.06414)
- 作者專案　[github.com/ChiShengChen/PSYCHO_GUNDAM](https://github.com/ChiShengChen/PSYCHO_GUNDAM)
- Chi-Sheng Chen　共同貢獻，列名第一

[![Psycho Gundam architecture](../diagrams/psychogundam.svg)](../diagrams/psychogundam.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Temporal decisions。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 把訊號解碼接到動作標籤，因此能分開討論分類結果、誤觸發與決策延遲。 |
| 限制 | 原文實驗只有一位參與者，顯示畫面也可能保留標籤或錄製線索。單次分類率不足以描述連續操作。 |
| 建議驗證 | 按完整錄製段落切分，去掉介面與提示，再離線比較逐窗與連續一致才接受的命令。測量誤觸發和延遲。 |

## Python 最小實驗

只處理離線標籤。連續三窗一致才接受，計算拒絕短暫雜訊所增加的延遲。

```bash
python timeseries/demo.py psychogundam
```

[定位到實作](../demo.py#L479)　·　[四組跨架構對照](../experiments.py)

```json
{
  "outputs": [
    "A",
    "B",
    "A",
    "B",
    "B",
    "B",
    "C"
  ],
  "accepted_at_zero_based_index": [
    [
      5,
      "B"
    ]
  ],
  "extra_windows": 2
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
