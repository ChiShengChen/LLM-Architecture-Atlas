# NECOMIMI　·　為什麼生成前先預測影像表示

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](qmcl.md)　·　[下一篇](eegtextcn.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 65　/　2025**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/necomimi.svg)

圖解依 2025 年期刊版。NERV 編碼腦波後，以擴散先驗預測接近 CLIP 的影像表示，再用 IP-Adapter 條件化影像生成器。2024 年預印本另列。

## 官方論文與程式

- JMIR Medical Informatics　[Exploring the Potential of Electroencephalography Signal–Based Image Generation Using Diffusion Models: Integrative Framework Combining Mixed Methods and Multimodal Analysis](https://medinform.jmir.org/2025/1/e72027/)
- 作者程式　[github.com/ChiShengChen/EEG_gen_img_NECOMIMI](https://github.com/ChiShengChen/EEG_gen_img_NECOMIMI)
- Chi-Sheng Chen　共同第一作者，列名第一
- 延伸　[2024 年 NECOMIMI 預印本，作者與期刊版有別](https://arxiv.org/abs/2410.00712)

[![NECOMIMI architecture](../diagrams/necomimi.svg)](../diagrams/necomimi.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 CLIP-like embedding。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以在進入生成器之前評估語意檢索，將表示對齊與影像品質分開分析。 |
| 限制 | 生成先驗可能自行補出合理細節。類別命中也無法證明畫面細節來自腦波。 |
| 建議驗證 | 固定生成種子與候選影像，比較一階段、兩階段、打亂 EEG 與空條件。分別報類別和同類內的個體圖像辨識。 |

## Python 最小實驗

將兩張同類刺激投影至同一個類別中心。比較粗分類和同類內檢索。

```bash
python timeseries/demo.py necomimi
```

[定位到實作](../demo.py#L504)　·　[四組跨架構對照](../experiments.py)

```json
{
  "category_hits": 4,
  "exact_hits": 2,
  "n": 4
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
