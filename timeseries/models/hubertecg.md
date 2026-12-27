# HuBERT-ECG · v4　·　哪些形狀會被分到同一群

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](clef.md)　·　[下一篇](ecgnat.md)

**TS 50　/　2026**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/hubertecg.svg)

先離線分群為訊號片段建立偽標籤，訓練上下文模型從遮住的位置預測所屬叢集。以 2026 年修訂預印本為準，初版於 2024 年公開。

## 官方論文與程式

- 預印本 v4　[HuBERT-ECG as a self-supervised foundation model for broad and scalable cardiac applications](https://www.medrxiv.org/content/10.1101/2024.11.14.24317328v4.full)
- 作者程式　[github.com/Edoar-do/HuBERT-ECG](https://github.com/Edoar-do/HuBERT-ECG)

[![HuBERT-ECG · v4 architecture](../diagrams/hubertecg.svg)](../diagrams/hubertecg.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Offline clustering。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以觀察離散目標怎麼影響不同資料來源上的表徵學習。 |
| 限制 | 分群解可能對增益或取樣設定敏感，叢集編號也沒有固定臨床涵義。 |
| 建議驗證 | 先只在訓練個案上分群，再對保留資料做振幅縮放，統計被改派的片段比例。 |

## Python 最小實驗

固定區域特徵，小幅移動離線分群中心，數出重新指派的樣本。

```bash
python timeseries/demo.py hubertecg
```

[定位到實作](../demo.py#L373)　·　[四組跨架構對照](../experiments.py)

```json
{
  "before": [
    0,
    0,
    1,
    1,
    1
  ],
  "after": [
    0,
    0,
    0,
    0,
    1
  ],
  "changed": 2
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
