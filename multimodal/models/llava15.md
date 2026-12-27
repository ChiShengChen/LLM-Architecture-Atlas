[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](blip2.md)　·　[同主題下一篇](qwen2vl.md)　·　[主圖鑑對照](../../models/llava-15.md)

# LLaVA 1.5 · 7B

MM 16　·　2023　·　視覺與語言的連接

取 24 × 24 個圖塊，透過兩層含 GELU 的逐位置投影接入語言模型，保留空間順序。

## 原始資料與程式

- 作者論文／報告　[Improved Baselines with Visual Instruction Tuning](https://arxiv.org/abs/2310.03744)
- 作者程式　[haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA)
- 補充　[7B 設定檔](https://huggingface.co/liuhaotian/llava-v1.5-7b/blob/main/config.json)

[![LLaVA 1.5 · 7B · MLP · 1024 to 4096 · Answer tokens](../diagrams/llava15.svg)](../diagrams/llava15.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　連接器結構簡單，可逐圖塊消融。
- **限制**　固定解析度下小字會被縮小，每張圖還要占 576 個視覺位置。
- **建議對照**　遮住承載答案的圖塊，再遮相同數量的隨機圖塊，比對答案機率變化。

## 怎麼讀原文

7B 設定指定 336 像素的 ViT-L/14、選取 patch 特徵及兩層 GELU 投影。下面的數量只適用於這個固定大小的圖像路徑，其他 LLaVA 變體可能切成多塊。

## Python 小實驗

用 336 方圖的實際位置數，計算投影前後張量元素與含 128 個文字詞元的總長。

```bash
python multimodal/demo.py llava15
```

[查看 llava15() 原始碼](../demo.py#L176)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "patches": 576,
  "in_elements": 589824,
  "out_elements": 2359296,
  "sequence": 704
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
