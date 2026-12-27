[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](colpali.md)

# WeMM-Embedding-Omni

MM 43　·　2026　·　跨模態檢索

查詢和候選兩端都能由交錯模態組成，利用封閉候選集的蒸餾訊號學向量檢索。

## 原始資料與程式

- 作者論文／報告　[WeMM-Embedding-Omni: Pushing the Embedding Frontier Across Modalities, Tasks, and Scales](https://arxiv.org/abs/2612.15097)
- 作者程式　[Tencent/WeMM-Embedding](https://github.com/Tencent/WeMM-Embedding)

[![WeMM-Embedding-Omni · Query / candidate vectors · Cross-media ranking](../diagrams/wemmomni.svg)](../diagrams/wemmomni.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　能先建候選索引，再以圖加文字的條件查找相關媒體。
- **限制**　訓練時的候選集可能缺少開放檢索中的近似錯例。
- **建議對照**　固定底圖，只修改查詢裡「保留」與「替換」兩個詞，檢查最相似結果是否翻轉。

## Python 小實驗

讓查詢同時帶圖和改色指令。用固定的候選索引，比較有無文字方向時的排序。

```bash
python multimodal/demo.py wemmomni
```

[查看 wemmomni() 原始碼](../demo.py#L373)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "image_only": [
    [
      0.707107,
      0.707107
    ]
  ],
  "mixed": [
    [
      1.0,
      0.0
    ],
    [
      0.0,
      1.0
    ]
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
