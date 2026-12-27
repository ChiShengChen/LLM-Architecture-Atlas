# Moirai-MoE　·　每個片段選擇自己的專家

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](moirai.md)　·　[下一篇](timerxl.md)

**TS 17　/　2024**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/moiraimoe.svg)

以單一輸入輸出投影搭配稀疏專家，模型根據每個位置的特徵決定分工，減少依頻率手選投影器的需要。

## 官方論文與程式

- 原始論文　[Moirai-MoE: Empowering Time Series Foundation Models with Sparse Mixture of Experts](https://arxiv.org/abs/2410.10469)
- 系列程式　[github.com/SalesforceAIResearch/uni2ts](https://github.com/SalesforceAIResearch/uni2ts)

[![Moirai-MoE architecture](../diagrams/moiraimoe.svg)](../diagrams/moiraimoe.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Token-wise routing。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一條序列中的趨勢與突然變動可走不同路徑。 |
| 限制 | 路由也可能只學到振幅或量測單位，難以直接解讀成季節性專家。 |
| 建議驗證 | 將同一序列乘常數再平移，檢查專家選擇有多少改變。 |

## Python 最小實驗

用兩個片段的斜率與振幅做玩具路由。測同序列的不同片段有沒有走向不同專家。

```bash
python timeseries/demo.py moiraimoe
```

[定位到實作](../demo.py#L144)　·　[四組跨架構對照](../experiments.py)

```json
{
  "expert_ids": [
    0,
    1,
    0
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
