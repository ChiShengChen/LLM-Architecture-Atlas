[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](pixtral.md)　·　[同主題下一篇](qwen3vl.md)

# InternVL 2.5 · 8B

MM 30　·　2024　·　視覺與語言的連接

先按長寬比切成方圖，單塊網格從 32 × 32 重排成 16 × 16。多塊時可加入縮圖提供全局線索。

## 原始資料與程式

- 作者論文／報告　[Expanding Performance Boundaries of Open-Source Multimodal Models with Model, Data, and Test-Time Scaling](https://arxiv.org/abs/2412.05271)
- 作者程式　[OpenGVLab/InternVL](https://github.com/OpenGVLab/InternVL)
- 補充　[8B 模型與分塊範例](https://huggingface.co/OpenGVLab/InternVL2_5-8B)

[![InternVL 2.5 · 8B · Pixel shuffle · 0.5 · Text response](../diagrams/internvl25.svg)](../diagrams/internvl25.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　能保留局部高解析度，位置數可以按塊估算。
- **限制**　跨塊的表格或物件關係可能斷裂，縮圖另占位置。
- **建議對照**　同一張表讓欄界對齊或跨越切縫，再比較有無縮圖時的跨欄問答。

## Python 小實驗

計算四個高解析度分塊與加上縮圖的差別。先重排再投影，單純重排不減少標量數。

```bash
python multimodal/demo.py internvl25
```

[查看 internvl25() 原始碼](../demo.py#L278)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "per_tile": 256,
  "four_tiles": 1024,
  "with_thumbnail": 1280
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
