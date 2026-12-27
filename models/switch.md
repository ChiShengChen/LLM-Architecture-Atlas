[← 全部模型](../README.md)　·　[上一篇](gpt-3.md)　·　[下一篇](gpt-j.md)　·　[研究比較](../docs/survey.md)

# Switch Base · 8 experts

011　/　2021　/　Google　/　**原始設定或模型卡**

編碼及解碼各有六個稀疏前饋層。路由器只選一個專家，並乘上該專家機率。

## 官方論文與程式

- **論文／技術報告**　[Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](https://arxiv.org/abs/2101.03961)
- **部分實作**　[Mesh TensorFlow · moe.py / Switch 路由](https://github.com/tensorflow/mesh/blob/master/mesh_tensorflow/transformer/moe.py)
- **原廠模型**　[google/switch-base-8](https://huggingface.co/google/switch-base-8)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/switch.py)

[![Switch Base · 8 experts · Top-1 every other FFN](../diagrams/switch.svg)](../diagrams/switch.svg)

## 適合與限制

- **優點**　同一個 token 只計算一條專家路徑，適合觀察參數容量與啟用量如何分離。
- **限制**　熱門專家達到容量上限時，部分 token 可能跳過專家計算，必須追蹤負載。

## 結構與證據

MHA | bucket bias | ReLU

| 欄位 | 數值 |
|---|---:|
| 編碼與解碼各自層數 | 12 |
| 主線寬度 | 768 |
| Q 頭 | 12 |
| KV 頭 | 12 |
| 每頭寬度 | 64 |
| 每專家中間維度 | 3,072 |
| 詞表列數 | 32,128 |
| 候選專家 | 8 |
| 每次選取 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

將來源倒序並固定解碼輸入，量測交叉注意力造成的輸出改變，同時測試解碼因果性。相對位置使用縮小的距離桶。 保留 top-1，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/switch.py
```

[入口及斷言](../examples/switch.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [google/switch-base-8 / config.json](https://huggingface.co/google/switch-base-8/blob/main/config.json)
