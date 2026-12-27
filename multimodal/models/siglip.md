[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](clap.md)　·　[同主題下一篇](imagebind.md)

# SigLIP

MM 13　·　2023　·　跨模態檢索

以帶正負符號的逐對 logistic 損失學配對，省去跨候選的 softmax 分母。圖中輸出是訓練目標。

## 原始資料與程式

- 作者論文／報告　[Sigmoid Loss for Language Image Pre-Training](https://arxiv.org/abs/2303.15343)
- 作者程式　[google-research/big_vision](https://github.com/google-research/big_vision)

[![SigLIP · Normalized vectors · Sigmoid pair loss](../diagrams/siglip.svg)](../diagrams/siglip.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可分塊累積損失，加入候選不會直接改變既有配對的 sigmoid 值。
- **限制**　負樣本比例與偏置仍影響學習，分數不能直接當校準機率。
- **建議對照**　固定打分矩陣的第一對並添加重複負例，分開檢查單對項和總損失。

## Python 小實驗

在相同正例後面加負例。單對 logistic 項固定，softmax 正例機率則依候選數變動。

```bash
python multimodal/demo.py siglip
```

[查看 siglip() 原始碼](../demo.py#L157)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "1": {
    "pair_loss": 0.126928,
    "softmax_prob": 0.952574
  },
  "8": {
    "pair_loss": 0.126928,
    "softmax_prob": 0.715156
  },
  "64": {
    "pair_loss": 0.126928,
    "softmax_prob": 0.23887
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
