[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](vilbert.md)　·　[同主題下一篇](oscar.md)

# UNITER

MM 02　·　2019　·　詞、區域與對齊

詞和區域共用自注意力。預訓練另以最優傳輸約束兩組向量的對齊，並在保留一個模態時遮住另一個。

## 原始資料與程式

- 作者論文／報告　[UNITER: UNiversal Image-TExt Representation Learning](https://arxiv.org/abs/1909.11740)
- 作者程式　[ChenRocks/UNITER](https://github.com/ChenRocks/UNITER)

[![UNITER · Joint token sequence · Alignment / matching](../diagrams/uniter.svg)](../diagrams/uniter.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可在早期利用完整句子消除區域歧義。
- **限制**　每個候選配對都需要聯合編碼，大型檢索庫重算昂貴。
- **建議對照**　以雙塔先選前 K 名，再量測聯合排序能否修正顏色互換的錯例。

## Python 小實驗

用二乘二的等質量指派示範傳輸限制，兩個詞獨立挑最近區域會搶到同一格。

```bash
python multimodal/demo.py uniter
```

[查看 uniter() 原始碼](../demo.py#L72)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "unconstrained": 0.15,
  "equal_mass_transport": 0.2
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
