[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](biomedclip.md)　·　[同主題下一篇](neurolm.md)　·　[時間序列角度](../../timeseries/models/merl.md)

# MERL · ECG

MM 19　·　2024　·　生醫圖像與電生理

利用成對心電訊號和報告學共同表示，CKEPE 讓候選類別可搭配心電知識描述。

## 原始資料與程式

- 作者論文／報告　[Zero-Shot ECG Classification with Multimodal Learning and Test-time Clinical Knowledge Enhancement](https://arxiv.org/abs/2403.06659)
- 作者程式　[cheliu-computation/MERL-ICML2024](https://github.com/cheliu-computation/MERL-ICML2024)

[![MERL · ECG · Projected embeddings · Zero-shot label ranking](../diagrams/merl.svg)](../diagrams/merl.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可直接比較標籤名稱和完整描述對檢索的影響。
- **限制**　模板化報告可能讓模型記住院區文字習慣，移除文字後表現可能改變。
- **建議對照**　依個案及院區切分，再比較標籤名、專業描述和打亂報告配對三種設定。

## Python 小實驗

固定 ECG 向量，從簡短標籤換成帶有第二個特徵的描述，量同一組候選的餘弦差距。

```bash
python multimodal/demo.py merl
```

[查看 merl() 原始碼](../demo.py#L195)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "short": 0.199007,
  "expanded": 1.547915
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
