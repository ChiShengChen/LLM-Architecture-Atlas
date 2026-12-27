[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](chameleon.md)　·　[同主題下一篇](bagel.md)

# Janus-Pro

MM 31　·　2025　·　圖像生成與統一模型

理解時讀取語意特徵，生成時預測離散圖像碼。兩條路徑依任務擇一使用，共享自回歸主幹。

## 原始資料與程式

- 作者論文／報告　[Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://arxiv.org/abs/2501.17811)
- 作者程式　[deepseek-ai/Janus](https://github.com/deepseek-ai/Janus)

[![Janus-Pro · Task-specific adapters · Text or visual codes](../diagrams/januspro.svg)](../diagrams/januspro.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可以分別調整理解所需的不變性和生成所需的重建精度。
- **限制**　兩套視覺表示需要各自維護，辨識正確也不保證能重畫。
- **建議對照**　同一組細色差圖片分別做辨識和重建，找出兩邊誤差不一致的樣本。

## 怎麼讀原文

表 4 的 7B 版本在 GenEval 總分為 0.80，單物件為 0.99，計數為 0.59，顏色歸屬為 0.66。即使物件能畫出來，顏色與物件的關係仍需單獨檢查。

## Python 小實驗

把左右亮度顛倒。示意語意路徑可忽略方向，逐位置離散碼仍可保留重建所需的順序。

```bash
python multimodal/demo.py januspro
```

[查看 januspro() 原始碼](../demo.py#L284)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "means": [
    0.515,
    0.515
  ],
  "codes": [
    [
      0,
      1
    ],
    [
      1,
      0
    ]
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
