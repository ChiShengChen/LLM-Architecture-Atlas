[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](siglip.md)　·　[同主題下一篇](colpali.md)

# ImageBind

MM 15　·　2023　·　跨模態檢索

以影像為共同錨點，讓文字、音訊、深度、熱影像和慣性訊號進入同一空間。每一對模態不必都有配對資料。

## 原始資料與程式

- 作者論文／報告　[ImageBind: One Embedding Space To Bind Them All](https://arxiv.org/abs/2305.05665)
- 作者程式　[facebookresearch/ImageBind](https://github.com/facebookresearch/ImageBind)

[![ImageBind · Image-paired training · Cross-modal retrieval](../diagrams/imagebind.svg)](../diagrams/imagebind.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可直接測試兩種未共同訓練的模態能否相互檢索。
- **限制**　共同影像無法唯一指定聲音，間接對齊可能只抓到場景。
- **建議對照**　從相同場景取不同聲音作為難負例，比較直接有配對及經影像連結的模態。

## Python 小實驗

兩種感官與影像各差 45 度，互相卻可相差 90 度。檢查共同錨點能保證什麼。

```bash
python multimodal/demo.py imagebind
```

[查看 imagebind() 原始碼](../demo.py#L170)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "to_image": [
    0.707107,
    0.707107
  ],
  "cross": 0.0
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
