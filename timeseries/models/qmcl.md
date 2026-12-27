# QMCL　·　量子特徵放在哪條分支

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](qeegcross.md)　·　[下一篇](necomimi.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 64　/　2025**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/qmcl.svg)

將 EEG 和影像編碼分支接入量子電路，正規化後計算批次兩兩餘弦相似度，對兩個檢索方向計算對比損失。

## 官方論文與程式

- IEEE ICASSP　[Quantum Multimodal Contrastive Learning Framework](https://doi.org/10.1109/ICASSP49660.2025.10889504)
- 作者程式　[github.com/ChiShengChen/QCL](https://github.com/ChiShengChen/QCL)
- Chi-Sheng Chen　第一作者
- 延伸　[公開預印本](https://arxiv.org/abs/2408.13919)

[![QMCL architecture](../diagrams/qmcl.svg)](../diagrams/qmcl.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Temperature scaling。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可逐一替換影像端、訊號端和投影頭，分辨差距來自哪一條分支。 |
| 限制 | 調整溫度可以讓機率更集中而不改變排序。候選集合、特徵維度與模擬成本都必須控制。 |
| 建議驗證 | 固定候選影像庫與特徵維度，分別使用兩端傳統、僅 EEG 端改動、僅影像端改動和雙端改動的配置。 |

## Python 最小實驗

比較溫度縮放對檢索第一名和正確目標機率的影響，正確的是第二項。

```bash
python timeseries/demo.py qmcl
```

[定位到實作](../demo.py#L495)　·　[四組跨架構對照](../experiments.py)

```json
{
  "scale_1": {
    "top_index": 0,
    "target_probability": 0.389348
  },
  "scale_20": {
    "top_index": 0,
    "target_probability": 0.354343
  }
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
