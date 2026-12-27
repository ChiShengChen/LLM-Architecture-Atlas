# Frontal EEG transfer　·　換一個收案來源，模型還準嗎

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](actsnet.md)　·　[下一篇](qeegnet.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 59　/　2023**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/frontal.svg)

這項合作研究以額葉腦波的 theta 與非線性特徵，比較分類器在試驗與門診資料的表現。這裡採它作為跨資料集評估的例子。

## 官方論文與程式

- Journal of Affective Disorders　[Prediction of antidepressant responses to non-invasive brain stimulation using frontal electroencephalogram signals: Cross-dataset comparisons and validation](https://doi.org/10.1016/j.jad.2023.08.059)
- 官方程式　未查到該篇公開程式。本頁附獨立撰寫的教學實驗。
- Chi-Sheng Chen　第二作者
- 延伸　[PubMed 摘要與作者序](https://pubmed.ncbi.nlm.nih.gov/37579885/)

[![Frontal EEG transfer architecture](../diagrams/frontal.svg)](../diagrams/frontal.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Source and target sets。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可用相同特徵比較來源內評估與跨來源外推，分開考察模型和收案來源的影響。 |
| 限制 | 資料來源、前處理和標籤比例可能一起改變。來源內準確率無法單獨支持跨中心部署或個人治療決策。 |
| 建議驗證 | 鎖定原始閾值，分來源列出陽性比例、敏感度與特異度。目標資料上的校準另算一個實驗。 |

## Python 最小實驗

兩群的類別間距相同。將第二群特徵整體加二，觀察來源閾值在目標群的表現。

```bash
python timeseries/demo.py frontal
```

[定位到實作](../demo.py#L439)　·　[四組跨架構對照](../experiments.py)

```json
{
  "source": 1,
  "shifted": 0.75
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
