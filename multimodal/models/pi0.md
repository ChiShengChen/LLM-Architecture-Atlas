[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](openvla.md)

# π₀

MM 29　·　2024　·　視覺語言動作模型

視覺語言前綴提供條件，動作專家在一段加噪的連續軌跡上預測速度，迭代形成動作區塊。

## 原始資料與程式

- 作者論文／報告　[π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164)
- 作者程式　[Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi)

[![π₀ · Cross-stream attention · Continuous action chunk](../diagrams/pi0.svg)](../diagrams/pi0.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　整段動作可同時建模，無須為每一維設詞彙格。
- **限制**　多次速度估計增加延遲，環境快速改變時舊區塊可能失效。
- **建議對照**　只做離線回放，改變整合步數和區塊長度，分開比較軌跡偏差與耗時。

## Python 小實驗

把三個時間點當成一整段動作，以歐拉法解 dx/dt = target − x。比較數值解與此玩具速度場的解析解。

```bash
python multimodal/demo.py pi0
```

[查看 pi0() 原始碼](../demo.py#L266)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "1": 0.069021,
  "4": 0.001351,
  "8": 0.0003
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
