# MERL · ECG　·　報告對波形增加了什麼資訊

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](ecgjepa.md)　·　[下一篇](heartlang.md)　·　[多模態角度](../../multimodal/models/merl.md)

**TS 46　/　2024**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/merl.svg)

用心電圖和成對報告建立跨模態表示。下游可以透過知識增強的候選文字描述做比對，此處著重試次配對品質。

## 官方論文與程式

- 原始論文　[Zero-Shot ECG Classification with Multimodal Learning and Test-time Clinical Knowledge Enhancement](https://arxiv.org/abs/2403.06659)
- 作者程式　[github.com/cheliu-computation/MERL-ICML2024](https://github.com/cheliu-computation/MERL-ICML2024)

[![MERL · ECG architecture](../diagrams/merl.svg)](../diagrams/merl.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Report embeddings。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可分開分析波形資訊、報告涵義和類別字面。 |
| 限制 | 醫院報告模板與縮寫可能變成檢索捷徑，錯配試次會污染監督。 |
| 建議驗證 | 固定同一人的兩次紀錄，交換兩份報告，檢查模型能否找回正確時點。 |

## Python 最小實驗

兩條波形和兩份文字的玩具嵌入，打亂報告配對後重新計算檢索正確數。

```bash
python timeseries/demo.py merl
```

[定位到實作](../demo.py#L336)　·　[四組跨架構對照](../experiments.py)

```json
{
  "paired": 2,
  "shuffled": 0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
