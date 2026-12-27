[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](imagebind.md)　·　[同主題下一篇](wemmomni.md)

# ColPali

MM 25　·　2024　·　跨模態檢索

每個查詢向量都和頁面圖塊比對，取各自最大值再相加。頁面不必先轉成 OCR 純文字。

## 原始資料與程式

- 作者論文／報告　[ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/abs/2407.01449)
- 作者程式　[illuin-tech/colpali](https://github.com/illuin-tech/colpali)

[![ColPali · Multi-vector index · Sum of maxima](../diagrams/colpali.svg)](../diagrams/colpali.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　能保留表格、插圖和版面線索，也能回查哪些區塊分數高。
- **限制**　多向量索引耗空間，個別最大值可能來自互不相干的列。
- **建議對照**　交換表格中兩列數字，對照只有詞袋、含上下文的圖塊和需要關係推理的題目。

## 怎麼讀原文

原論文表 2 在 ViDoRe 以 nDCG@5 衡量頁面排序。BiPali 的平均值為 58.8，ColPali 為 81.3，兩者差 22.5 分。這是文件找回的證據，並未測量找回後的答案是否正確。

## Python 小實驗

問題是藍盒裡有鑰匙嗎？三維依序表示藍、紅、鑰匙。分開找詞與找綁定後的局部特徵會得出不同結果。

```bash
python multimodal/demo.py colpali
```

[查看 colpali() 原始碼](../demo.py#L238)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "blue": {
    "bag": 0.816497,
    "separate": 1.414214,
    "bound": 1.0
  },
  "red": {
    "bag": 0.816497,
    "separate": 1.707107,
    "bound": 0.707107
  },
  "reordered": {
    "bag": 0.816497,
    "separate": 1.414214,
    "bound": 1.0
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
