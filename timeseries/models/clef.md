# CLEF　·　負例是否應該一視同仁

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](xecg.md)　·　[下一篇](hubertecg.md)

**TS 49　/　2025**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/clef.svg)

利用已知的風險摘要調整負例的對比權重，讓相似背景的樣本在訓練中受到不同程度的推離。

## 官方論文與程式

- 原始論文　[CLEF: Clinically-Guided Contrastive Learning for Electrocardiogram Foundation Models](https://arxiv.org/abs/2512.02180)
- 作者程式　[github.com/Nokia-Bell-Labs/ecg-foundation-model](https://github.com/Nokia-Bell-Labs/ecg-foundation-model)

[![CLEF architecture](../diagrams/clef.svg)](../diagrams/clef.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Risk metadata。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 在有額外資料的情況下，可研究負例關係是否改善單導程遷移。 |
| 限制 | 需要額外背景欄位，缺失模式與族群差異可能直接影響權重。 |
| 建議驗證 | 保留相同配對和訓練預算，比較均勻權重、真實權重和隨機打亂的權重。 |

## Python 最小實驗

固定一個正例與兩個負例的分數，改變其中一個負例的權重，觀察正例機率。

```bash
python timeseries/demo.py clef
```

[定位到實作](../demo.py#L368)　·　[四組跨架構對照](../experiments.py)

```json
{
  "0.25": 0.783701,
  "1": 0.511607,
  "2": 0.349716
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
