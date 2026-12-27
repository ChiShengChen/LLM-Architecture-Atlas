# TabPFN-TS　·　把日期換成特徵列

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](timerxl.md)　·　[下一篇](moirai2.md)

**TS 19　/　2025**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/tabpfn.svg)

將歷史轉成有答案的資料列，預測日期只給當時可取得的特徵，借用表格基礎模型完成情境內回歸。

## 官方論文與程式

- 原始論文　[From Tables to Time: Extending TabPFN-v2 to Time Series Forecasting](https://arxiv.org/abs/2501.02945)
- 作者程式　[github.com/PriorLabs/tabpfn-time-series](https://github.com/PriorLabs/tabpfn-time-series)

[![TabPFN-TS architecture](../diagrams/tabpfn.svg)](../diagrams/tabpfn.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Target-free queries。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 在週期和節假日訊號強時，能直接測試日曆特徵的價值。 |
| 限制 | 絕對日期特徵無法自動保證趨勢外推，欄位生成也可能洩漏未來。 |
| 建議驗證 | 刻意使用相同星期但不同季節的時間點，檢查只給星期會遺失哪些資訊。 |

## Python 最小實驗

把週日、週一與週四編碼成週期特徵。週日和週一在圓上相鄰。

```bash
python timeseries/demo.py tabpfn
```

[定位到實作](../demo.py#L158)　·　[四組跨架構對照](../experiments.py)

```json
{
  "sun_mon": 0.867767,
  "sun_thu": 1.949856
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
