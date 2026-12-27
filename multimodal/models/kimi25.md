[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](qwen3vl.md)　·　[同主題下一篇](gemma4e2b.md)　·　[主圖鑑對照](../../models/kimi-k25.md)

# Kimi K2.5

MM 38　·　2026　·　視覺與語言的連接

視覺骨幹用 14 像素圖塊，配合空間合併和時間池化，把連續畫面交給稀疏語言主幹。

## 原始資料與程式

- 作者論文／報告　[Kimi K2.5: Visual Agentic Intelligence](https://arxiv.org/abs/2602.02276)
- 模型原始碼　[moonshotai/Kimi-K2.5](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/modeling_kimi_k25.py)
- 補充　[視覺與語言設定檔](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/config.json)

[![Kimi K2.5 · Spatial merge + time pool · Text / tool call](../diagrams/kimi25.svg)](../diagrams/kimi25.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　相鄰畫面的冗餘可以在語言端之前減少。
- **限制**　短暫閃現的訊息可能被時間聚合沖淡。
- **建議對照**　對相同畫面插入一幀提示，改變它相對池化窗口的位置並量測可見度。

## Python 小實驗

在假設的等權時間池化中改變窗口，觀察單幀訊號的最大振幅。窗口非原廠預設。

```bash
python multimodal/demo.py kimi25
```

[查看 kimi25() 原始碼](../demo.py#L340)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "1": 1,
  "2": 0.5,
  "4": 0.25
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
