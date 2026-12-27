[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](pi0.md)

# OpenVLA · 7B

MM 24　·　2024　·　視覺語言動作模型

串接兩種視覺特徵，把連續控制量依各維訓練分布的第 1 與 99 百分位截取後離散化。

## 原始資料與程式

- 作者論文／報告　[OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246)
- 作者程式　[openvla/openvla](https://github.com/openvla/openvla)

[![OpenVLA · 7B · Concatenate + project · 256 bins per dimension](../diagrams/openvla.svg)](../diagrams/openvla.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　動作可沿用語言模型的詞元預測與訓練工具。
- **限制**　大幅動作可能被截斷，細微動作受到量化誤差影響。
- **建議對照**　只用離線軌跡，分開量測分位範圍內的量化和範圍外的飽和誤差。

## 怎麼讀原文

原論文表 2 在八種 BridgeData V2 任務、每方法 80 次試跑下比較推論精度。bfloat16 與 int4 的顯存用量為 16.8 和 7.0 GB，成功率為 71.3 ± 4.8% 和 71.9 ± 4.7%（標準誤）。此處量化的是權重，下方格點實驗量化的是輸出動作。

## Python 小實驗

將示範分位界設為正負一，做 256 格均勻量化，觀察超出邊界時的飽和誤差。

```bash
python multimodal/demo.py openvla
```

[查看 openvla() 原始碼](../demo.py#L230)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "inside": 0.002656,
  "outside": 0.503906
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
