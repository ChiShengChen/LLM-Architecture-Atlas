[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](dalle.md)　·　[同主題下一篇](sd3.md)

# Latent Diffusion

MM 06　·　2021　·　圖像生成與統一模型

在自編碼器的低解析度潛空間中去噪，把文字條件送入 U-Net 的交叉注意力。

## 原始資料與程式

- 作者論文／報告　[High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752)
- 作者程式　[CompVis/latent-diffusion](https://github.com/CompVis/latent-diffusion)

[![Latent Diffusion · Cross-attention · VAE image decoder](../diagrams/ldm.svg)](../diagrams/ldm.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　縮小空間網格可以減少每一步要處理的位置數。
- **限制**　重建細節受自編碼器限制，推論還要多次去噪。
- **建議對照**　固定初始噪聲，比較步數、延遲和小字可讀性，另外量原圖經 VAE 往返的誤差。

## Python 小實驗

固定潛碼與雜訊，用已知雜訊作理想去噪，再把估計偏移 0.1 觀察誤差。

```bash
python multimodal/demo.py ldm
```

[查看 ldm() 原始碼](../demo.py#L103)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "clean": 0.75,
  "oracle": 0.75,
  "biased": 0.616667
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
