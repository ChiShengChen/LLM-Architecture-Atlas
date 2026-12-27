[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](leaf.md)　·　[時間序列角度](../../timeseries/models/brainomni2.md)

# BrainOmni2

MM 44　·　2026　·　生醫圖像與電生理

查詢式空間注意力（QSA）以固定數量的查詢整理不同數目的感測器。第一階段以指定感測器重建來學離散碼，後續以遮罩學時間表示。

## 原始資料與程式

- 作者論文／報告　[A generalisable foundation model of human electrophysiology with a shared cortical representation](https://arxiv.org/abs/2612.34320)
- 專案頁，未見實作　[OpenTSLab/BrainOmni2](https://github.com/OpenTSLab/BrainOmni2)

[![BrainOmni2 · Query-based spatial attention · Masked temporal learning](../diagrams/brainomni2.svg)](../diagrams/brainomni2.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。 截至本版核對，作者庫列有 README 和 LICENSE，尚未看到訓練或推論原始碼。

## 優點與限制

- **優點**　能把換導程與換時間模型分開研究，潛在位置數不跟著導程數增加。
- **限制**　固定查詢仍可能記住配置。潛變量沒有天然的腦源定位保證。
- **建議對照**　讓訊號與座標同步重排，再只重排座標，最後做未見配置的留出評估。

## 怎麼讀原文

方法段的每個時間位置接收 C 個感測器詞元和 Q 個查詢。輸出保留查詢列。保持座標和訊號配對時，通道重新排序應保留聚合結果。缺失電極會拿走資訊，與重排是兩個不同實驗。圖 4 的三類動作想像從 BCI-IV-2a 直接轉到 PhysioNet-MI，平衡準確率為 0.5584。另在目標資料擬合探針所得 0.7053 屬於不同設定。

## Python 小實驗

用兩個固定查詢讀三個或兩個人造感測器。輸出長度不變，缺少導程仍可改變內容。

```bash
python multimodal/demo.py brainomni2
```

[查看 brainomni2() 原始碼](../demo.py#L379)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "full": [
    0.972338,
    -0.639218
  ],
  "shuffled": [
    0.972338,
    -0.639218
  ],
  "missing": [
    0.976287,
    0.523713
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
