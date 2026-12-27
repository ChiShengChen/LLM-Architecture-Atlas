[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](videollava.md)　·　[同主題下一篇](qwen25omni.md)

# InternVideo2

MM 21　·　2024　·　語音、影片與串流

圖按訓練階段閱讀。先學被遮住的影音結構，再做跨模態對比，最後讓語言模型讀取影片回答問題。

## 原始資料與程式

- 作者論文／報告　[InternVideo2: Scaling Foundation Models for Multimodal Video Understanding](https://arxiv.org/abs/2403.15377)
- 作者程式　[OpenGVLab/InternVideo](https://github.com/OpenGVLab/InternVideo)

[![InternVideo2 · Contrastive alignment · Retrieval or dialogue](../diagrams/internvideo2.svg)](../diagrams/internvideo2.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　同一視覺底座可支援表徵、檢索與問答的分層評估。
- **限制**　對話改善可能出自語言端，不能直接歸功於時間理解。
- **建議對照**　用固定影片和負例，在檢索與問答兩階段分別測前後順序辨識。

## Python 小實驗

固定等距取幀間隔，掃描不同起點，計算只有兩幀的事件有幾次能被看見。

```bash
python multimodal/demo.py internvideo2
```

[查看 internvideo2() 原始碼](../demo.py#L209)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "1": 1,
  "2": 1,
  "4": 0.5,
  "8": 0.25
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
