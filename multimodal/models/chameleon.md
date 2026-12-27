[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](sd3.md)　·　[同主題下一篇](januspro.md)

# Chameleon

MM 23　·　2024　·　圖像生成與統一模型

把圖像碼和文字排進同一個自回歸序列，允許在兩種模態間切換。圖示為論文設計，下載版需另核對可用輸出。

## 原始資料與程式

- 作者論文／報告　[Chameleon: Mixed-Modal Early-Fusion Foundation Models](https://arxiv.org/abs/2405.09818)
- 作者程式　[facebookresearch/chameleon](https://github.com/facebookresearch/chameleon)

[![Chameleon · Interleaved vocabulary · Mixed tokens in paper](../diagrams/chameleon.svg)](../diagrams/chameleon.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　圖文交替可以用統一的下一詞元目標表達。
- **限制**　長圖片序列消耗上下文，離散視覺字典會限制重建精度。
- **建議對照**　固定第二張圖，替換第一張圖並追問指涉，檢查模型是否只依賴最近一張。

## Python 小實驗

交錯兩個文字與圖像區塊，顯示因果遮罩下各位置實際能讀到的圖像碼數。

```bash
python multimodal/demo.py chameleon
```

[查看 chameleon() 原始碼](../demo.py#L224)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "stream": "TTIIITTII",
  "visible_images": [
    0,
    0,
    1,
    2,
    3,
    3,
    3,
    4,
    5
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
