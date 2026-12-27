# Chronos-3 · Base　·　分位數如何保持順序

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](t0.md)　·　[下一篇](timeh2o.md)

**TS 26　/　2026**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/chronos3.svg)

在時間和群組方向做注意力。從中位數向兩側累加非負增量，另有總和、最大和最小值的預測頭。選用文字時先轉為事件敘述再編碼。

## 官方論文與程式

- 官方模型卡　[amazon/chronos-3-base](https://huggingface.co/amazon/chronos-3-base)
- 作者程式　[github.com/amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting)
- [權重版本與模型規格](https://huggingface.co/amazon/chronos-3-base/blob/main/config.json)

[![Chronos-3 · Base architecture](../diagrams/chronos3.svg)](../diagrams/chronos3.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Optional text tokens。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 分位數按構造排序，另能顯式詢問整段統計。 |
| 限制 | 分位數有序並不保證涵蓋率正確，轉譯事件時也可能丟失時間條件。 |
| 建議驗證 | 固定同一數值序列，只更換文字事件日期，另用無文字版檢查區間校準。 |

## Python 最小實驗

中位數向外累加非負增量。檢查有序性，並展示排序仍可能漏掉真值。

```bash
python timeseries/demo.py chronos3
```

[定位到實作](../demo.py#L204)　·　[四組跨架構對照](../experiments.py)

```json
{
  "quantiles": [
    1,
    3,
    4,
    4,
    6
  ],
  "ordered": true,
  "covers_8": false
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
