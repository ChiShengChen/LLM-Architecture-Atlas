[← 全部模型](../README.md)　·　[上一篇](deepseek-v41.md)　·　[下一篇](mistral-5-nano.md)　·　[研究比較](../docs/survey.md)

# MiniMax M3.1 Flash

116　/　2026　/　MiniMax　/　**原始設定或模型卡**

M3 開頭的三個完整注意力層在此改用稀疏注意力。FFN 的前三層仍然是稠密路徑，兩個排程不同。

[![MiniMax M3.1 Flash · Sparse attention in all 60](../diagrams/minimax-m31.svg)](../diagrams/minimax-m31.svg)

## 適合與限制

- **優點**　連最早處理長輸入的層也能限制注意力讀取，適合研究超長預填。
- **限制**　早期層缺少完整注意力的保底路徑，需要量測初步索引對低顯著性資訊的召回。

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
python examples/minimax-m31.py
```

[入口及斷言](../examples/minimax-m31.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 查核來源

1. [MiniMaxAI/MiniMax-M3.1-Flash / config.json](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/config.json)
2. [模型卡 · MiniMaxAI/MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
