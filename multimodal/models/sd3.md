[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](ldm.md)　·　[同主題下一篇](chameleon.md)

# Stable Diffusion 3

MM 20　·　2024　·　圖像生成與統一模型

兩組權重分別處理文字與影像，在注意力中共用可讀取的序列。訓練以修正流學習速度場。

## 原始資料與程式

- 作者論文／報告　[Scaling Rectified Flow Transformers for High-Resolution Image Synthesis](https://arxiv.org/abs/2403.03206)
- 作者程式　[Stability-AI/sd3-ref](https://github.com/Stability-AI/sd3-ref)

[![Stable Diffusion 3 · Joint attention · MMDiT · Flow update to image](../diagrams/sd3.svg)](../diagrams/sd3.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　兩個模態能保留各自的變換，又能在多層交換資訊。
- **限制**　序列聯合後注意力負擔增加，採樣品質受步數與時間安排影響。
- **建議對照**　固定提示、初始噪聲和求解器，比較不同步數下的字形與物件關係。

## Python 小實驗

保留兩路不同的值投影，讓影像查詢同時讀到文字與自身，對照只讀自身。

```bash
python multimodal/demo.py sd3
```

[查看 sd3() 原始碼](../demo.py#L203)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "separate": [
    [
      0.25
    ]
  ],
  "joint": [
    [
      1.163823
    ]
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
