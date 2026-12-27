# PatchTST　·　分段能省掉多少計算

[← 表示學習與切段](../README.md#features)　·　[綜述與證據](../review.md)　·　[上一篇](ts2vec.md)　·　[下一篇](moment.md)

**TS 02　/　2022**　·　[影片筆記 00:00](../video/README.md)　·　[下載 SVG](../diagrams/patchtst.svg)

把各變量分開切成可重疊片段，各通道共用編碼器。此處畫監督預測路徑，原文亦研究遮罩預訓練。

## 官方論文與程式

- 原始論文　[A Time Series is Worth 64 Words: Long-term Forecasting with Transformers](https://arxiv.org/abs/2211.14730)
- 作者程式　[github.com/yuqinie98/PatchTST](https://github.com/yuqinie98/PatchTST)

[![PatchTST architecture](../diagrams/patchtst.svg)](../diagrams/patchtst.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Shared weights。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 固定時間跨度時，可透過步幅縮短注意力序列。 |
| 限制 | 獨立通道缺少直接的跨變量互動，短暫事件還可能落在切段邊緣。 |
| 建議驗證 | 固定歷史長度，把預測所需的訊號只放在另一通道，對照允許通道混合的模型。 |

## Python 最小實驗

每通道 512 點，長 16、步距 8、不補邊。計算單頭完整注意力矩陣的格數。

```bash
python timeseries/demo.py patchtst
```

[定位到實作](../demo.py#L45)　·　[四組跨架構對照](../experiments.py)

```json
{
  "tokens": 63,
  "pairs": 3969,
  "raw_pairs": 262144
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
