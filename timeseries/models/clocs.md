# CLOCS　·　正例可以是誰

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[下一篇](heartbeit.md)

**TS 40　/　2020**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/clocs.svg)

把相同個案、相近時間或不同導程的訊號組成不同的對比學習任務。這是心電表徵預訓練的代表前導方法。

## 官方論文與程式

- 原始論文　[CLOCS: Contrastive Learning of Cardiac Signals Across Space, Time, and Patients](https://arxiv.org/abs/2005.13249)
- 作者程式　[github.com/danikiyasseh/CLOCS](https://github.com/danikiyasseh/CLOCS)

[![CLOCS architecture](../diagrams/clocs.svg)](../diagrams/clocs.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Patient matching。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能用同一批紀錄直接研究正例定義的效果。 |
| 限制 | 同人正例可能強化身分資訊，使隨機切片的測試分數過度樂觀。 |
| 建議驗證 | 同樣的片段先以人為單位切分，再改為隨機切窗，觀察兩種評估落差。 |

## Python 最小實驗

計算跨訓練與測試邊界重複出現的人數。

```bash
python timeseries/demo.py clocs
```

[定位到實作](../demo.py#L298)　·　[四組跨架構對照](../experiments.py)

```json
{
  "by_window": 4,
  "by_person": 0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
