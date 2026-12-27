[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](blip.md)　·　[同主題下一篇](blip2.md)

# Flamingo

MM 09　·　2022　·　視覺與語言的連接

每張影像或影片先重採樣成固定視覺記憶，語言層間插入帶閘門的交叉注意力。原論文與 OpenFlamingo 重作分列。

## 原始資料與程式

- 作者論文／報告　[Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198)
- 第三方重作　[mlfoundations/open_flamingo](https://github.com/mlfoundations/open_flamingo)
- 補充　[OpenFlamingo 重作論文](https://arxiv.org/abs/2308.01390)

[![Flamingo · Perceiver · 64 latents · Next text token](../diagrams/flamingo.svg)](../diagrams/flamingo.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。 原始 Flamingo 的完整實作未隨論文發布，第三方連結供比較。

## 優點與限制

- **優點**　交錯示例能在語言主幹凍結時引導新任務。
- **限制**　需維護圖文指涉遮罩，示例順序也會影響預測。
- **建議對照**　固定最後一張圖，把前兩組示例交換順序，對照關閉視覺閘門的輸出。

## Python 小實驗

固定文字殘差和視覺讀值，只改閘門。初始化為零時，視覺路徑對殘差沒有貢獻。

```bash
python multimodal/demo.py flamingo
```

[查看 flamingo() 原始碼](../demo.py#L125)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "0": 0.2,
  "1": 0.773156,
  "-1": -0.373156
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
