[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](whisper.md)　·　[同主題下一篇](internvideo2.md)

# Video-LLaVA

MM 17　·　2023　·　語音、影片與串流

先在投影前對齊圖片與影片的特徵空間，讓同一個投影器把兩種表示交給語言模型。

## 原始資料與程式

- 作者論文／報告　[Video-LLaVA: Learning United Visual Representation by Alignment Before Projection](https://arxiv.org/abs/2311.10122)
- 作者程式　[PKU-YuanGroup/Video-LLaVA](https://github.com/PKU-YuanGroup/Video-LLaVA)

[![Video-LLaVA · Shared projection · Video / image answer](../diagrams/videollava.svg)](../diagrams/videollava.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　相同問答介面可比較靜態和動態場景。
- **限制**　模型可能靠單張關鍵畫面答對，時間順序仍未被測到。
- **建議對照**　對「先放下還是先拿起」建立正播、倒播與只保留中間幀三組。

## Python 小實驗

倒播同一組幀，平均值相同，時間差分的方向會反轉。

```bash
python multimodal/demo.py videollava
```

[查看 videollava() 原始碼](../demo.py#L182)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "pooled": [
    0.5,
    0.5
  ],
  "signed": [
    0.8,
    -0.8
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
