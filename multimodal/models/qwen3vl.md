[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](internvl25.md)　·　[同主題下一篇](kimi25.md)　·　[主圖鑑對照](../../models/qwen-3-vl.md)

# Qwen3-VL · 8B

MM 36　·　2025　·　視覺與語言的連接

除了最後一層，另取視覺索引 8、16、24 的特徵注入早期文字層。位置設計交錯分配時間與空間資訊。

## 原始資料與程式

- 作者論文／報告　[Qwen3-VL Technical Report](https://arxiv.org/abs/2511.21631)
- 作者程式　[QwenLM/Qwen3-VL](https://github.com/QwenLM/Qwen3-VL)
- 補充　[8B 設定檔](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/blob/main/config.json)

[![Qwen3-VL · 8B · 2 × 2 merger + DeepStack · Text answer](../diagrams/qwen3vl.svg)](../diagrams/qwen3vl.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　細節可經多層路徑進入解碼器，不必將所有中間表示串成更長的序列。
- **限制**　要保留中間特徵並正確對齊每個視覺位置，移植時容易漏接。
- **建議對照**　保持輸入位置數相同，只移除中間注入，分開評估小字和整圖分類。

## 怎麼讀原文

表 9 的 DeepStack 消融使用內部 15B-A2B 主幹，兩組各預訓練 2,000 億詞元，未做後訓練。平均分由 74.7 升到 76.0，TVQA 欄則由 80.6 變成 80.5。這組結果無法直接當成此 8B 成品的增益。

## Python 小實驗

取三層特徵做示意性的相加注入，對比若改用串接需要多少位置。省略轉換權重。

```bash
python multimodal/demo.py qwen3vl
```

[查看 qwen3vl() 原始碼](../demo.py#L325)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "input": 196,
  "after_add": 196,
  "if_concatenated": 784,
  "first_value": 2.0
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
