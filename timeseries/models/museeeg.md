# Mind’s Eye · MUSE　·　配對之外，樣本之間也要相似嗎

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](qeegnet.md)　·　[下一篇](psychogundam.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 61　/　2024**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/museeeg.svg)

先把 EEG 與影像投影到共同空間，再比較批次內的腦波相似矩陣與影像相似矩陣。以可調權重把這個約束加到 InfoNCE。

## 官方論文與程式

- 預印本　[Mind’s Eye: Image Recognition by EEG via Multimodal Similarity-Keeping Contrastive Learning](https://arxiv.org/abs/2406.16910)
- 作者程式　[github.com/ChiShengChen/MUSE_EEG](https://github.com/ChiShengChen/MUSE_EEG)
- Chi-Sheng Chen　第一作者

[![Mind’s Eye · MUSE architecture](../diagrams/museeeg.svg)](../diagrams/museeeg.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Similarity matrices。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同時觀察個別配對與群體結構，可直接拆掉相似度項檢驗它的貢獻。 |
| 限制 | 兩個空間在整體旋轉後可以保有相同的內部幾何，逐筆檢索仍可能失敗。批次組成也會影響這項約束。 |
| 建議驗證 | 固定同一影像編碼器和未見類別清單，對照僅 InfoNCE、加入結構項及打亂刺激配對。 |

## Python 最小實驗

將整組向量旋轉 90 度。內部兩兩相似度相同，跨模態逐筆配對會怎樣？

```bash
python timeseries/demo.py museeeg
```

[定位到實作](../demo.py#L469)　·　[四組跨架構對照](../experiments.py)

```json
{
  "same_gram": true,
  "correct_pairs": 0,
  "n": 4
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
