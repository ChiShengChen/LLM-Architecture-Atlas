# BIOT　·　跨資料集訊號如何排成一句話

[← 跨訊號、光學脈波與睡眠](../README.md#bio)　·　[綜述與證據](../review.md)　·　[下一篇](papagei.md)

**TS 52　/　2023**　·　[影片筆記 01:54](../video/README.md)　·　[下載 SVG](../diagrams/biot.svg)

每個通道切成固定長度的片段，取局部頻譜特徵加上通道和相對時間位置，再排進同一個序列。

## 官方論文與程式

- 原始論文　[BIOT: Cross-data Biosignal Learning in the Wild](https://arxiv.org/abs/2305.10351)
- 作者程式　[github.com/ycq091044/BIOT](https://github.com/ycq091044/BIOT)

[![BIOT architecture](../diagrams/biot.svg)](../diagrams/biot.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Channel embeddings。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以讓不同通道組合和不同時長的紀錄共用骨幹。 |
| 限制 | 相同取樣點數在不同取樣率下代表不同頻帶解析度。 |
| 建議驗證 | 分別固定點數和秒數，比較同一頻率訊號在兩種取樣率下的頻譜格點。 |

## Python 最小實驗

以頻率格距 fs/N 比較固定點數與固定秒數切窗。

```bash
python timeseries/demo.py biot
```

[定位到實作](../demo.py#L385)　·　[四組跨架構對照](../experiments.py)

```json
[
  {
    "hz": 200,
    "fixed_200_points": 1.0,
    "fixed_one_second": 1.0
  },
  {
    "hz": 500,
    "fixed_200_points": 2.5,
    "fixed_one_second": 1.0
  }
]
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
