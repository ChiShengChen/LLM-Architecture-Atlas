[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](uniter.md)

# Oscar

MM 03　·　2020　·　詞、區域與對齊

把偵測器預測的類別名稱當成文字錨點。物件詞讓視覺特徵和句子有共同的詞彙。

## 原始資料與程式

- 作者論文／報告　[Oscar: Object-Semantics Aligned Pre-training for Vision-Language Tasks](https://arxiv.org/abs/2004.06165)
- 作者程式　[microsoft/Oscar](https://github.com/microsoft/Oscar)

[![Oscar · Words + tags + regions · Pair / task prediction](../diagrams/oscar.svg)](../diagrams/oscar.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　對常見物件，可直接檢查標籤是否構成對齊線索。
- **限制**　錯標會提供具誤導性的文字提示，標籤也缺少完整關係。
- **建議對照**　交換兩張照片的物件標籤並固定區域特徵，量測預測跟隨哪一方。

## Python 小實驗

把圖像證據和偵測標籤等權合併，錯誤標籤能改變同一個詞的匹配結果。

```bash
python multimodal/demo.py oscar
```

[查看 oscar() 原始碼](../demo.py#L80)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "right_tag": 0.970143,
  "wrong_tag": 0.393919
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
