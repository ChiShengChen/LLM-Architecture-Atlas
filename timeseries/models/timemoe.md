# Time-MoE　·　總參數和實際啟動量

[← 單序列、長歷史與機率預測](../README.md#forecast)　·　[綜述與證據](../review.md)　·　[上一篇](bolt.md)　·　[下一篇](timesfm25.md)

**TS 11　/　2024**　·　[影片筆記 00:19](../video/README.md)　·　[下載 SVG](../diagrams/timemoe.svg)

在因果網路的前饋部分引入稀疏專家，搭配多解析度輸出，讓不同時間位置使用不同參數子集。

## 官方論文與程式

- 原始論文／技術報告　[Time-MoE: Billion-Scale Time Series Foundation Models with Mixture of Experts](https://arxiv.org/abs/2409.16040)
- 作者程式　[github.com/Time-MoE/Time-MoE](https://github.com/Time-MoE/Time-MoE)

[![Time-MoE architecture](../diagrams/timemoe.svg)](../diagrams/timemoe.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Routed experts。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可增加模型容量，同時限制每個位置參與的專家數。 |
| 限制 | 專家負載不均與跨裝置搬移會影響實際延遲，總參數仍須儲存。 |
| 建議驗證 | 按尖峰期和平穩期分組，對照路由分布、最高負載與端到端時間。 |

## Python 最小實驗

四位專家每次選兩位，檢查五個輸入的實際負載。

```bash
python timeseries/demo.py timemoe
```

[定位到實作](../demo.py#L104)　·　[四組跨架構對照](../experiments.py)

```json
{
  "load": [
    5,
    4,
    1,
    0
  ],
  "active_per_input": 2
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
