# ECG-NAT　·　逐步擴大能看見的區域

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](hubertecg.md)

**TS 51　/　2026**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/ecgnat.svg)

先遮罩重建多導程心電圖，再用監督對比和交叉熵調整分類表示。此處作為專項架構對照。

## 官方論文與程式

- 原始論文　[ECG-NAT: A Self-supervised Neighborhood Attention Transformer for Multi-lead Electrocardiogram Classification](https://arxiv.org/abs/2605.13194)
- 作者程式　[github.com/Mahsagazeran/ECG-NAT](https://github.com/Mahsagazeran/ECG-NAT)

[![ECG-NAT architecture](../diagrams/ecgnat.svg)](../diagrams/ecgnat.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Local neighborhoods。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 局部鄰域節省直接比對的組合數，階層結構可再整合較長的節律。 |
| 限制 | 若影響判斷的是兩個相距甚遠的事件，局部窗口需要足夠深度才能串起兩者。 |
| 建議驗證 | 固定兩段事件形狀，只改距離，對照不同窗口與深度的判別曲線。 |

## Python 最小實驗

固定步距一、鄰域寬五、無降採樣。計算內部位置隨層數增加的感受野。

```bash
python timeseries/demo.py ecgnat
```

[定位到實作](../demo.py#L380)　·　[四組跨架構對照](../experiments.py)

```json
{
  "1": 5,
  "2": 9,
  "6": 25
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
