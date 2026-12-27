[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](januspro.md)

# BAGEL · 7B-MoT

MM 33　·　2025　·　圖像生成與統一模型

保留視覺語意和像素潛碼兩條路徑，以分組規則控制可見性，使用不同專家處理理解和影像生成。

## 原始資料與程式

- 作者論文／報告　[Emerging Properties in Unified Multimodal Pretraining](https://arxiv.org/abs/2505.14683)
- 作者程式　[ByteDance-Seed/Bagel](https://github.com/ByteDance-Seed/Bagel)
- 補充　[7B-MoT 模型卡](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT)

[![BAGEL · 7B-MoT · Interleaved groups · Text logits / flow](../diagrams/bagel.svg)](../diagrams/bagel.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可在同一交錯上下文中讀圖、討論和編輯。
- **限制**　多輪編輯要保存大量條件，遮罩與專家分配也較複雜。
- **建議對照**　只改杯子顏色，同時計算遮罩外區域的漂移與指定區域的修改成功率。

## Python 小實驗

示範分組注意力。文字按因果順序，圖像組內可彼此讀取，但不可讀到後面的編輯問題。

```bash
python multimodal/demo.py bagel
```

[查看 bagel() 原始碼](../demo.py#L298)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "groups": [
    0,
    1,
    2,
    2,
    2,
    3
  ],
  "visible": [
    [
      1,
      0,
      0,
      0,
      0,
      0
    ],
    [
      1,
      1,
      0,
      0,
      0,
      0
    ],
    [
      1,
      1,
      1,
      1,
      1,
      0
    ],
    [
      1,
      1,
      1,
      1,
      1,
      0
    ],
    [
      1,
      1,
      1,
      1,
      1,
      0
    ],
    [
      1,
      1,
      1,
      1,
      1,
      1
    ]
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
