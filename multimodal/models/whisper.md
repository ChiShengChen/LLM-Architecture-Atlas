[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](avhubert.md)　·　[同主題下一篇](videollava.md)

# Whisper

MM 10　·　2022　·　語音、影片與串流

把聲音轉為頻譜，以語言、工作和時間戳記等特殊詞元控制轉錄或英譯，長錄音要另外決定切窗。

## 原始資料與程式

- 作者論文／報告　[Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356)
- 作者程式　[openai/whisper](https://github.com/openai/whisper)

[![Whisper · Decoder cross-attention · Transcript / timestamp](../diagrams/whisper.svg)](../diagrams/whisper.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　文字與時間資訊共用解碼介面，便於建立字幕。
- **限制**　長音檔的分段和先前文字可能帶來重複或靜音誤轉。
- **建議對照**　把同一句話移到視窗邊緣，量首尾漏字與重複，加入靜音對照。

## Python 小實驗

用半開區間切分 31 秒語音，對比不重疊與重疊 1 秒時是否有一窗能完整容納跨界詞。

```bash
python multimodal/demo.py whisper
```

[查看 whisper() 原始碼](../demo.py#L132)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "nonoverlap": 0,
  "overlap": 1
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
