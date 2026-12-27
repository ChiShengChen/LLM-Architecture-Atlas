[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](ldm.md)

# DALL·E

MM 05　·　2021　·　圖像生成與統一模型

先把訓練圖片壓成離散碼，再讓 Transformer 依序預測圖像碼。生成時從文字開始，圖片端代表訓練目標。

## 原始資料與程式

- 作者論文／報告　[Zero-Shot Text-to-Image Generation](https://arxiv.org/abs/2102.12092)
- 部分實作　[openai/DALL-E](https://github.com/openai/DALL-E)

[![DALL·E · Text prefix + image codes · Image codes to pixels](../diagrams/dalle.svg)](../diagrams/dalle.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　文字和影像可共用離散序列的預測目標。
- **限制**　逐碼生成隨長度增加，量化損失也限制細節。官方庫公開離散 VAE。
- **建議對照**　先測編解碼重建，確認細小文字在生成器介入前是否已經丟失。

## Python 小實驗

四個灰階碼做最近鄰量化，觀察逐碼生成前已經損失多少資訊。

```bash
python multimodal/demo.py dalle
```

[查看 dalle() 原始碼](../demo.py#L96)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "indices": [
    0,
    0,
    2,
    3
  ],
  "reconstruction_mse": 0.009728
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
