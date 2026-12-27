[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](medgemma15.md)　·　[同主題下一篇](brainomni2.md)　·　[時間序列角度](../../timeseries/models/leaf.md)

# LEAF · v3

MM 41　·　2026　·　生醫圖像與電生理

先用時頻重建學腦波表示，再用任務指令調節查詢，將結果與候選類別文字比對。這裡採用 2026 年的 v3，初稿於 2025 年發表。

## 原始資料與程式

- 作者論文／報告　[LEAF: Language-EEG Aligned Foundation Model for Brain-computer interfaces](https://arxiv.org/abs/2509.24302v3)
- 作者程式　[Jiang-Muyun/LEAF](https://github.com/Jiang-Muyun/LEAF)

[![LEAF · v3 · EEG Q-Former · Zero-shot class scores](../diagrams/leaf.svg)](../diagrams/leaf.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　同段 EEG 能針對不同任務取出不同資訊，適合測試標籤語意。
- **限制**　類別名稱和指令措辭可能洩漏資料集身分，換標籤字面也可能改變結果。
- **建議對照**　同義改寫、任務互換及受試者內訊號打亂分開測，另設純提示詞基線。

## 怎麼讀原文

v3 表 10 在多任務指令調整下，OpenBMI-MI 的平衡準確率從僅用交叉注意力的 0.7136 到完整 IQF 的 0.7278，增加 1.42 個百分點。圖 9 是另一個設定，使用 Qwen3-Embedding-4B 時，加入任務和目標指令讓留出的 Dreyer2023 從 0.499 到 0.593，Weibo2014 則從 0.589 到 0.587。兩種設計不可混為同一項零樣本結果。

## Python 小實驗

固定腦波片段，讓任務查詢改變片段權重，再與相同的候選標籤做比對。

```bash
python multimodal/demo.py leaf
```

[查看 leaf() 原始碼](../demo.py#L358)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "task_by_label": [
    [
      0.990393,
      0.138283
    ],
    [
      0.221094,
      0.975253
    ]
  ],
  "signal_removed": [
    [
      0.737154,
      0.675725
    ],
    [
      0.737154,
      0.675725
    ]
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
