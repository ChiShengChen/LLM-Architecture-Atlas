# EEG-JEPA　·　目標是由誰定義的

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](leaf.md)　·　[下一篇](mindeeg.md)

**TS 37　/　2026**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/eegjepa.svg)

完整片段送進指數移動平均的教師。學生只看被遮住部分之外的內容，預測教師在多尺度電極與時間區域的表示。

## 官方論文與程式

- 原始論文　[EEG-JEPA: Structured Latent Prediction for EEG Foundation Models](https://arxiv.org/abs/2608.00114)
- 作者程式　[github.com/SWF-hao/EEG-JEPA-official](https://github.com/SWF-hao/EEG-JEPA-official)

[![EEG-JEPA architecture](../diagrams/eegjepa.svg)](../diagrams/eegjepa.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 EMA teacher。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 能控制遮罩的空間連續性，避免只靠相鄰電極內插。 |
| 限制 | 教師與學生可能共同忽略罕見短暫波形，低預測誤差不能排除此情況。 |
| 建議驗證 | 固定遮罩比例，比較零散遮罩、整段遮罩與同側相鄰電極遮罩。 |

## Python 最小實驗

在 4×4 格點遮住四格，計算仍能從四鄰取得幾條可見邊。

```bash
python timeseries/demo.py eegjepa
```

[定位到實作](../demo.py#L275)　·　[四組跨架構對照](../experiments.py)

```json
{
  "block": 8,
  "scattered": 12
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
