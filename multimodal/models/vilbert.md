[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](uniter.md)

# ViLBERT

MM 01　·　2019　·　詞、區域與對齊

各自編碼詞與偵測器框出的區域，透過多層雙向注意力交換訊息。圖中把重複的交換壓成一次。

## 原始資料與程式

- 作者論文／報告　[ViLBERT: Pretraining Task-Agnostic Visiolinguistic Representations for Vision-and-Language Tasks](https://arxiv.org/abs/1908.02265)
- 作者程式　[jiasenlu/vilbert_beta](https://github.com/jiasenlu/vilbert_beta)

[![ViLBERT · Two-way co-attention · Region or pair score](../diagrams/vilbert.svg)](../diagrams/vilbert.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可沿著詞到區域的路徑檢查指涉。
- **限制**　候選框漏掉小物件時，後段很難補回證據。
- **建議對照**　固定問句，分別移除目標框和同面積的背景框，比較答案降幅。

## Python 小實驗

雙向注意力分別讀取對方的值，兩路輸出長度由各自的查詢決定。

```bash
python multimodal/demo.py vilbert
```

[查看 vilbert() 原始碼](../demo.py#L64)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "word_reads": [
    [
      0.934406,
      0.065594
    ],
    [
      0.081194,
      0.918806
    ]
  ],
  "region_reads": [
    [
      0.982014,
      0.017986
    ],
    [
      0.017986,
      0.982014
    ],
    [
      0.310026,
      0.689974
    ]
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
