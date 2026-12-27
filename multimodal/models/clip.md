[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](clap.md)

# CLIP

MM 04　·　2021　·　跨模態檢索

各自把圖和句子壓成向量，以同批次內雙向交叉熵學習配對。推論時可用類別描述做零樣本分類。

## 原始資料與程式

- 作者論文／報告　[Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020)
- 作者程式　[openai/CLIP](https://github.com/openai/CLIP)

[![CLIP · L2-normalized vectors · Image / text ranking](../diagrams/clip.svg)](../diagrams/clip.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可事先索引整個圖庫，查詢只需編一次。
- **限制**　單一分數無法指出是哪個區域支持答案，提示詞也會改變排名。
- **建議對照**　固定照片，只交換紅盒和藍盒的描述，分開回報整圖命中率與成對排序正確率。

## Python 小實驗

歸一化後做雙向配對，交換兩句描述再算一次平均交叉熵。較低表示指定配對更合理。

```bash
python multimodal/demo.py clip
```

[查看 clip() 原始碼](../demo.py#L87)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "paired_loss": 0.011296,
  "swapped_loss": 4.488963
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
