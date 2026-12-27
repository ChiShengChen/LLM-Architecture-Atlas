# BENDR　·　遮住特徵後，哪些片段算負例

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[下一篇](labram.md)

**TS 28　/　2021**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/bendr.svg)

先用時域卷積壓縮連續 EEG，再遮住編碼特徵，讓上下文從候選片段中辨認正確表示。

## 官方論文與程式

- 原始論文　[BENDR · Using Transformers and a Contrastive Self-Supervised Learning Task to Learn From Massive Amounts of EEG Data](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2021.653659/full)
- 作者程式　[github.com/SPOClab-ca/BENDR](https://github.com/SPOClab-ca/BENDR)

[![BENDR architecture](../diagrams/bendr.svg)](../diagrams/bendr.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Distractor vectors。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 不用每個時間點的人工標籤就能學長短時間結構。 |
| 限制 | 若負例來自不同人的不同儀器，分類可能只需要辨認個人或裝置。 |
| 建議驗證 | 固定上下文，對照同人同段附近、同人遠處與跨人三種負例。 |

## Python 最小實驗

查詢與一個正例的相似度固定，逐步加入遠或近的干擾片段。

```bash
python timeseries/demo.py bendr
```

[定位到實作](../demo.py#L222)　·　[四組跨架構對照](../experiments.py)

```json
{
  "far": 0.982014,
  "near": 0.524979,
  "both": 0.519979
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
