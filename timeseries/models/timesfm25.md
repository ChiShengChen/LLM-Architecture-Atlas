# TimesFM 2.5 · 200M　·　從點預測延伸到區間

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](timemoe.md)　·　[下一篇](sundial.md)

**TS 12　/　2025**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/timesfm25.svg)

此版不需要頻率指示器。公開設定有 128 點的輸出片段，另可啟用連續分位數頭處理最長 1,024 點的區間輸出。

## 官方論文與程式

- 官方模型卡　[google/timesfm-2.5-200m-pytorch](https://huggingface.co/google/timesfm-2.5-200m-pytorch)
- 系列程式　[github.com/google-research/timesfm](https://github.com/google-research/timesfm)
- 延伸　[原始家族論文](https://arxiv.org/abs/2310.10688)
- [權重版本與模型規格](https://huggingface.co/google/timesfm-2.5-200m-transformers/blob/main/config.json)

[![TimesFM 2.5 · 200M architecture](../diagrams/timesfm25.svg)](../diagrams/timesfm25.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Long horizon head。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一條歷史可同時檢查中心誤差與區間涵蓋。 |
| 限制 | 歷史上限、單步輸出長度和分位數頭範圍是三種不同的限制。 |
| 建議驗證 | 依預測距離分箱計算涵蓋率與平均區間寬度，不要只列整段平均。 |

## Python 最小實驗

同一組十個預測誤差，把對稱區間拉寬，同時計算涵蓋率和全寬。

```bash
python timeseries/demo.py timesfm25
```

[定位到實作](../demo.py#L111)　·　[四組跨架構對照](../experiments.py)

```json
[
  {
    "width": 2,
    "coverage": 0.5
  },
  {
    "width": 4,
    "coverage": 0.8
  },
  {
    "width": 10,
    "coverage": 1
  }
]
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
