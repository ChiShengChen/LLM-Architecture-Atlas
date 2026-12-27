# EEG2TEXT-CN　·　讀中文時，模型靠腦波還是前文

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](necomimi.md)　·　[下一篇](spdeeg.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 66　/　2025**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/eegtextcn.svg)

研究在 ChineseEEG 子集把讀字時段對齊文字，用 NICE-EEG 卷積骨幹和 MiniLM 文字表示進行學習。解碼器結合腦波與先前詞元。

## 官方論文與程式

- 預印本 v3　[EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG](https://arxiv.org/abs/2506.00854v3)
- 官方程式　未查到該篇公開程式。本頁附獨立撰寫的教學實驗。
- Chi-Sheng Chen　第三作者
- 延伸　[ChineseEEG 資料集論文](https://doi.org/10.1038/s41597-024-03398-7)

[![EEG2TEXT-CN architecture](../diagrams/eegtextcn.svg)](../diagrams/eegtextcn.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Prefix conditioning。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可分別移除訊號與文字前文，測量各自對預測的貢獻。 |
| 限制 | 研究設有已知句首及固定長度的輸入條件。訓練時若提供正確前文，結果不能直接外推到自由生成。 |
| 建議驗證 | 同一切分下比較正確前文和自由解碼，各自加入空訊號、跨句重排和真配對。另以段落分組避免同文洩漏。 |

## Python 最小實驗

讓前文強烈偏向同一個候選字。換掉訊號後，答案和正解機率是否同時改變？

```bash
python timeseries/demo.py eegtextcn
```

[定位到實作](../demo.py#L513)　·　[四組跨架構對照](../experiments.py)

```json
{
  "matched": {
    "top_index": 0,
    "target_probability": 0.993307
  },
  "blank": {
    "top_index": 0,
    "target_probability": 0.952574
  },
  "mismatched": {
    "top_index": 0,
    "target_probability": 0.731059
  }
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
