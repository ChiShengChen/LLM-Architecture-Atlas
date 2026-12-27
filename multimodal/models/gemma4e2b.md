[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](kimi25.md)　·　[同主題下一篇](gemma4unified.md)

# Gemma 4 · E2B

MM 39　·　2026　·　視覺與語言的連接

用專門的影像和聲音編碼器。視覺端可用 3 × 3 池化，聲音頻譜經兩次卷積下採樣，再進入 Conformer。

## 原始資料與程式

- 作者論文／報告　[Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770)
- 系列程式　[google-deepmind/gemma](https://github.com/google-deepmind/gemma)
- 補充　[E2B 模型卡](https://huggingface.co/google/gemma-4-E2B-it)

[![Gemma 4 · E2B · Projected inputs + text · Text response](../diagrams/gemma4e2b.svg)](../diagrams/gemma4e2b.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　各感官可以在接入語言主幹前整理局部結構。
- **限制**　需要維護兩組前處理與編碼器，文字端位置數低估總成本。
- **建議對照**　同長音訊與同面積圖片分別計時，拆出預處理、感知端及第一個輸出詞元。

## Python 小實驗

在 384 方圖、3 × 3 空間池化和音訊兩次步幅二的設定下分別算長度，忽略填補。

```bash
python multimodal/demo.py gemma4e2b
```

[查看 gemma4e2b() 原始碼](../demo.py#L346)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "visual_patches": 576,
  "visual_pooled": 64,
  "hypothetical_100_mel_frames": 25
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
