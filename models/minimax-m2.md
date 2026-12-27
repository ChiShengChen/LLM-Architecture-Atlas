[← 全部模型](../README.md)　·　[上一篇](qwen-3-vl.md)　·　[下一篇](kimi-linear.md)　·　[研究比較](../docs/survey.md)

# MiniMax M2

078　/　2025　/　MiniMax　/　**原始設定或模型卡**

每頭 128 個通道只有 64 個做旋轉。模型以 48 個查詢頭及 8 個 KV 頭配合稀疏 FFN。

## 官方論文與程式

- **版本公告**　[MiniMax M2 & Agent](https://www.minimax.io/news/minimax-m2)
- **官方專案**　[MiniMax · M2 部署專案](https://github.com/MiniMax-AI/MiniMax-M2)
- **原廠模型**　[MiniMaxAI/MiniMax-M2](https://huggingface.co/MiniMaxAI/MiniMax-M2)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/minimax-m2.py)

[![MiniMax M2 · 256-way routing · 8 active](../diagrams/minimax-m2.svg)](../diagrams/minimax-m2.svg)

## 適合與限制

- **優點**　把旋轉通道、KV 分組和路由分開配置，能逐項調查資源使用。
- **限制**　路由只選八條分支仍有 256 份候選權重，單批次容易受記憶體頻寬限制。

## 結構與證據

GQA | partial RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 62 |
| 主線寬度 | 3,072 |
| Q 頭 | 48 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 1,536 |
| 詞表列數 | 200,064 |
| 位置欄位 | 196,608 |
| 候選專家 | 256 |
| 每次選取 | 8 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/minimax-m2.py
```

[入口及斷言](../examples/minimax-m2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [MiniMaxAI/MiniMax-M2 / config.json](https://huggingface.co/MiniMaxAI/MiniMax-M2/blob/main/config.json)
