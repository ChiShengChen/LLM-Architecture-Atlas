[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](flamingo.md)

# BLIP

MM 08　·　2022　·　視覺與語言的連接

同一套設計切換對比、配對判斷和生成三種目標。CapFilt 在建立資料時產生並過濾描述，圖示聚焦後兩種目標。

## 原始資料與程式

- 作者論文／報告　[BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation](https://arxiv.org/abs/2201.12086)
- 作者程式　[salesforce/BLIP](https://github.com/salesforce/BLIP)

[![BLIP · Cross-attention in ITM / LM · Pair score / caption](../diagrams/blip.svg)](../diagrams/blip.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可用便宜的對比搜尋先縮小範圍，再對候選做細讀。
- **限制**　自動過濾可能排掉少見但正確的描述，需稽核保留樣本。
- **建議對照**　按物件頻率分層抽樣，比較過濾前後少見詞的保留率。

## Python 小實驗

用配對分數篩選候選圖說，算出保留率和正確描述的召回率。

```bash
python multimodal/demo.py blip
```

[查看 blip() 原始碼](../demo.py#L117)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "0.3": {
    "kept": 3,
    "recall": 1.0
  },
  "0.8": {
    "kept": 1,
    "recall": 0.5
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
