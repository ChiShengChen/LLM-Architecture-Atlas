[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](clip.md)　·　[同主題下一篇](siglip.md)

# LAION CLAP

MM 11　·　2022　·　跨模態檢索

以自然語言標註聲音事件，融合長音訊的整體與局部訊息後與文字配對。

## 原始資料與程式

- 作者論文／報告　[Large-scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation](https://arxiv.org/abs/2211.06687)
- 作者程式　[LAION-AI/CLAP](https://github.com/LAION-AI/CLAP)

[![LAION CLAP · Shared embedding space · Audio / text ranking](../diagrams/clap.svg)](../diagrams/clap.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　能用文字尋找環境聲音，不需要先把聲音轉成逐字稿。
- **限制**　整段向量可能掩蓋短暫事件，排名高也不提供時間戳。
- **建議對照**　把同一聲響置入長度不同的背景，固定音量後觀察排名。

## Python 小實驗

固定一次短聲響，加長背景。對比平均池化與取最佳窗的文字匹配分數，兩者是教學基線。

```bash
python multimodal/demo.py clap
```

[查看 clap() 原始碼](../demo.py#L139)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "2": {
    "global_cosine": 0.707107,
    "best_window": 1.0
  },
  "16": {
    "global_cosine": 0.066519,
    "best_window": 1.0
  },
  "128": {
    "global_cosine": 0.007874,
    "best_window": 1.0
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
