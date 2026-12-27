# ST-MEM　·　遮住一段或整條導程

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](heartbeit.md)　·　[下一篇](ecgfm.md)

**TS 42　/　2024**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/stmem.svg)

把各導程切成片段並保留導程識別，遮罩後由編碼器利用可見時空關係，解碼階段分導程重建。

## 官方論文與程式

- 原始論文　[Guiding Masked Representation Learning to Capture Spatio-Temporal Relationship of Electrocardiogram](https://arxiv.org/abs/2402.09450)
- 作者程式　[github.com/vuno/ST-MEM](https://github.com/vuno/ST-MEM)

[![ST-MEM architecture](../diagrams/stmem.svg)](../diagrams/stmem.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Lead identity。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以區分跨導程相關性和單導程局部形狀的貢獻。 |
| 限制 | 同時刻其他導程可能讓局部內插太容易，重建進步未必能轉移到缺導程。 |
| 建議驗證 | 遮住同樣多的位置，一次遮掉整條訊號、一次讓所有導程缺失同一時段。 |

## Python 最小實驗

遮掉相同數量的格子，檢查每條導程仍可見多少時間片段。

```bash
python timeseries/demo.py stmem
```

[定位到實作](../demo.py#L310)　·　[四組跨架構對照](../experiments.py)

```json
{
  "one_lead": [
    0,
    4,
    4,
    4
  ],
  "one_time": [
    3,
    3,
    3,
    3
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
