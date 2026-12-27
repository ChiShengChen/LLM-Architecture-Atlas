[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](qwen2vl.md)　·　[同主題下一篇](internvl25.md)

# Pixtral · 12B

MM 28　·　2024　·　視覺與語言的連接

圖像依原始比例切成方格，以列分隔符和末尾標記保留二維邊界，序列長度會隨形狀改變。

## 原始資料與程式

- 作者論文／報告　[Pixtral 12B](https://arxiv.org/abs/2410.07073)
- 推論程式　[mistralai/mistral-inference](https://github.com/mistralai/mistral-inference)

[![Pixtral · 12B · Row breaks + image end · Text response](../diagrams/pixtral.svg)](../diagrams/pixtral.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　文件和長條圖較容易保留原構圖。
- **限制**　同面積不同列數也會改變序列開銷，寬幅內容仍可能被縮小。
- **建議對照**　把等面積的橫圖和直圖放入同樣的預算，分開記錄圖塊數與列標記。

## Python 小實驗

假設最後一列以結束符取代換列符，等面積圖的開銷取決於列數。

```bash
python multimodal/demo.py pixtral
```

[查看 pixtral() 原始碼](../demo.py#L260)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "256x512": {
    "patches": 512,
    "markers": 16,
    "total": 528
  },
  "512x256": {
    "patches": 512,
    "markers": 32,
    "total": 544
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
