[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](gemma4e2b.md)　·　[同主題下一篇](qwen4.md)

# Gemma 4 · 12B Unified

MM 40　·　2026　·　視覺與語言的連接

原始 RGB 圖塊與音訊取樣段經線性映射接入共享主幹，沒有獨立深層視覺或音訊編碼器。

## 原始資料與程式

- 作者論文／報告　[Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770)
- 系列程式　[google-deepmind/gemma](https://github.com/google-deepmind/gemma)
- 補充　[12B Unified 模型卡](https://huggingface.co/google/gemma-4-12B-it)

[![Gemma 4 · 12B Unified · Linear projections + text · Text response](../diagrams/gemma4unified.svg)](../diagrams/gemma4unified.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可直接從輸入形狀估計第一層要消化的標量與向量數。
- **限制**　局部感知工作移入共享網路，不能從少一個編碼器推得整體更快。
- **建議對照**　控制媒體長度，分別記錄第一層前後的資料量與完整推論時間。

## Python 小實驗

把 384 方圖和一秒 16 kHz 單聲道分段，分清楚每段的標量數與輸出的段數。

```bash
python multimodal/demo.py gemma4unified
```

[查看 gemma4unified() 原始碼](../demo.py#L352)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "image_scalars": 6912,
  "image_patches": 64,
  "samples_per_segment": 640,
  "segments_per_second": 25
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
