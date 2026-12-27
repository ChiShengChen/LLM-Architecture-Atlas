[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](merl.md)　·　[同主題下一篇](brainomni.md)　·　[時間序列角度](../../timeseries/models/neurolm.md)

# NeuroLM

MM 26　·　2024　·　生醫圖像與電生理

先學時頻離散詞彙，再做多通道自回歸預訓練及指令調整，讓不同任務以文字表達輸出。

## 原始資料與程式

- 作者論文／報告　[NeuroLM: A Universal Multi-task Foundation Model for Bridging the Gap between Language and EEG Signals](https://arxiv.org/abs/2409.00101)
- 作者程式　[935963004/NeuroLM](https://github.com/935963004/NeuroLM)

[![NeuroLM · EEG and text tokens · Task response](../diagrams/neurolm.svg)](../diagrams/neurolm.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可分別量測量化器品質和下游指令解碼品質。
- **限制**　量化使相近片段映成同一碼，任務措辭也可能影響分類。
- **建議對照**　先按受試者隔離資料，再對保留或隨機打亂時間片的同一任務比較。

## Python 小實驗

對兩個人造導程的片段量化，顯示不同輸入可能共享詞元，以及每個時間點的通道索引。

```bash
python multimodal/demo.py neurolm
```

[查看 neurolm() 原始碼](../demo.py#L248)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "time_by_channel": [
    [
      0,
      1
    ],
    [
      0,
      1
    ],
    [
      2,
      0
    ]
  ],
  "first_two_identical": true
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
