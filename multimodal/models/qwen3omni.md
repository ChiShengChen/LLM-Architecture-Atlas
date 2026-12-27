[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](qwen25omni.md)

# Qwen3-Omni

MM 35　·　2025　·　語音、影片與串流

語音路徑使用多碼本表示，Talker 預測離散聲音資訊後由因果卷積網路合成。圖聚焦語音版本。

## 原始資料與程式

- 作者論文／報告　[Qwen3-Omni Technical Report](https://arxiv.org/abs/2509.17765)
- 作者程式　[QwenLM/Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni)

[![Qwen3-Omni · MoE Thinker · Causal ConvNet speech](../diagrams/qwen3omni.svg)](../diagrams/qwen3omni.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　因果合成可以在完整回答結束前開始輸出。
- **限制**　多碼本推論與串流緩衝仍會帶來延遲，文字正確也可能發音錯誤。
- **建議對照**　固定文本和輸出取樣率，分開報首包時間、斷流率和回轉錄字錯率。

## Python 小實驗

對兩個玩具碼本的重建值做因果卷積。改動最後一幀再檢查較早的聲音有沒有改變。

```bash
python multimodal/demo.py qwen3omni
```

[查看 qwen3omni() 原始碼](../demo.py#L316)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "first": [
    0.5625,
    0.375,
    1.0
  ],
  "edited": [
    0.5625,
    0.375,
    -0.125
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
