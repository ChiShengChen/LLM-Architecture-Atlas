[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](flamingo.md)　·　[同主題下一篇](llava15.md)

# BLIP-2

MM 12　·　2023　·　視覺與語言的連接

第一階段學圖文表示，第二階段把查詢輸出映射到凍結語言模型。圖示省略語言端的額外提示詞。

## 原始資料與程式

- 作者論文／報告　[BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](https://arxiv.org/abs/2301.12597)
- 作者程式　[salesforce/LAVIS](https://github.com/salesforce/LAVIS)

[![BLIP-2 · Q-Former cross-attention · Text continuation](../diagrams/blip2.svg)](../diagrams/blip2.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　送入語言模型的視覺前綴長度固定，容易規劃預算。
- **限制**　查詢壓縮可能略過細字，影像編碼與交叉注意力成本仍隨輸入增加。
- **建議對照**　依字高分組，測同圖放大前後 OCR 表現，另記視覺端延遲。

## 怎麼讀原文

原論文第 3 節採用 32 個可學習查詢。下方程式只對照一次交叉注意力的讀取位置數，不含 Q-Former 內的自注意力與多階段訓練。

## Python 小實驗

以 32 個固定查詢交叉讀取不同長度的記憶。輸出長度不變，分數矩陣的元素數會變動。

```bash
python multimodal/demo.py blip2
```

[查看 blip2() 原始碼](../demo.py#L148)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "256": {
    "output": 32,
    "pairs": 8192
  },
  "576": {
    "output": 32,
    "pairs": 18432
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
