# Chronos-Bolt　·　直接輸出多步分位數

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](ttm.md)　·　[下一篇](timemoe.md)

**TS 10　/　2024**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/bolt.svg)

保留 T5 編解碼框架，改以數值片段進入編碼器，一次輸出多個未來位置的分位數。

## 官方論文與程式

- 官方模型卡　[amazon/chronos-bolt-base](https://huggingface.co/amazon/chronos-bolt-base)
- 作者程式　[github.com/amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting)
- 延伸　[Chronos 方法論文](https://arxiv.org/abs/2403.07815)

[![Chronos-Bolt architecture](../diagrams/bolt.svg)](../diagrams/bolt.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Direct readout。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 不用為每一條未來樣本反覆解碼，就能得到各時刻區間。 |
| 限制 | 逐時刻邊際分位數不足以決定整天總用量的分位數。 |
| 建議驗證 | 固定每個時刻的數值分布，只交換樣本路徑的配對，檢查總和分布。 |

## Python 最小實驗

兩組兩步路徑逐步分布一致。比較各步最大值與整段和的最大值。

```bash
python timeseries/demo.py bolt
```

[定位到實作](../demo.py#L97)　·　[四組跨架構對照](../experiments.py)

```json
{
  "together": {
    "marginals": [
      [
        0,
        2
      ],
      [
        0,
        2
      ]
    ],
    "max_total": 4
  },
  "opposite": {
    "marginals": [
      [
        0,
        2
      ],
      [
        0,
        2
      ]
    ],
    "max_total": 2
  }
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
