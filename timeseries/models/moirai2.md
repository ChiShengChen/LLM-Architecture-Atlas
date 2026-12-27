# Moirai 2.0-R · Small　·　缺值和真實零值

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](tabpfn.md)　·　[下一篇](toto.md)

**TS 20　/　2025**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/moirai2.svg)

把是否觀測到的資訊放進分段表示，預訓練加入片段隨機遮罩，改採多詞元預測與分位數損失。

## 官方論文與程式

- 官方模型卡　[Salesforce/moirai-2.0-R-small](https://huggingface.co/Salesforce/moirai-2.0-R-small)
- 系列程式　[github.com/SalesforceAIResearch/uni2ts](https://github.com/SalesforceAIResearch/uni2ts)
- 延伸　[原始家族論文](https://arxiv.org/abs/2402.02592)
- [權重版本與模型規格](https://huggingface.co/Salesforce/moirai-2.0-R-small/blob/main/config.json)

[![Moirai 2.0-R · Small architecture](../diagrams/moirai2.svg)](../diagrams/moirai2.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Missingness features。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可保留缺失型態，並在單次計算中預測多段未來。 |
| 限制 | 若訓練缺失模式與部署不同，原本有用的遮罩訊號可能反過來干擾。 |
| 建議驗證 | 保持觀測值不變，改成整段離線與散點遺漏兩種遮罩，分別量測誤差。 |

## Python 最小實驗

把零值和缺測都填為零，再加入可觀測旗標。

```bash
python timeseries/demo.py moirai2
```

[定位到實作](../demo.py#L165)　·　[四組跨架構對照](../experiments.py)

```json
{
  "filled": [
    3,
    0,
    0,
    2
  ],
  "observed": [
    1,
    0,
    1,
    1
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
