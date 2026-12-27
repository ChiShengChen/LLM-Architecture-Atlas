[← 全部模型](../README.md)　·　[上一篇](deepseek-v4.md)　·　[下一篇](nanbeige-42.md)　·　[研究比較](../docs/survey.md)

# MiniMax M3

105　/　2026　/　MiniMax　/　**原始設定或模型卡**

前三層仍做完整注意力，之後用 MSA 選 128 個位置為單位的區塊。專家層也從第四層開始。

## 官方論文與程式

- **方法論文**　[MiniMax Sparse Attention](https://arxiv.org/abs/2606.13392)
- **部分實作**　[MiniMax · MSA 稀疏注意力核心](https://github.com/MiniMax-AI/MSA)
- **原廠模型**　[MiniMaxAI/MiniMax-M3](https://huggingface.co/MiniMaxAI/MiniMax-M3)

方法論文與核心程式說明 MSA。完整模型的設定另見模型頁。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/minimax-m3.py)

[![MiniMax M3 · 3 full then sparse attention](../diagrams/minimax-m3.svg)](../diagrams/minimax-m3.svg)

## 適合與限制

- **優點**　整塊選取可配合連續記憶體讀取，比任意散落索引更容易整批處理。
- **限制**　一個命中的位置可能帶入許多不相關鄰居，區塊界線還會影響選取。

## 結構與證據

Block-sparse GQA | partial RoPE | Gated MLP

| 欄位 | 數值 |
|---|---:|
| 層數 | 60 |
| 主線寬度 | 6,144 |
| Q 頭 | 64 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 3,072 |
| 詞表列數 | 200,064 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 128 |
| 每次選取 | 4 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

只允許看已出現的鍵，依區塊最大值挑選兩組。微型區塊大小為二，沒有實作供應商核心及草稿頭。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-4，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/minimax-m3.py
```

[入口及斷言](../examples/minimax-m3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [MiniMaxAI/MiniMax-M3 / config.json](https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/config.json)
2. [模型卡 · MiniMaxAI/MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
