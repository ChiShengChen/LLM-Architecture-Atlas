[← 全部模型](../README.md)　·　[上一篇](gemma-3.md)　·　[下一篇](qwen-3.md)　·　[研究比較](../docs/survey.md)

# Llama 4 Scout · 17B-16E

064　/　2025　/　Meta　/　**原廠資料＋轉換設定**

文字和影像早期融合，局部旋轉層與不套 RoPE 的全域層交錯。10M 是官方宣稱上限，形狀參照轉換設定。

## 官方論文與程式

- **模型卡**　[Llama 4 Scout · 17B-16E](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E)
- **模型實作**　[Meta · Llama 4 / model.py](https://github.com/meta-llama/llama-models/blob/main/models/llama4/model.py)
- **原廠模型**　[meta-llama/Llama-4-Scout-17B-16E](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llama-4.py)

[![Llama 4 Scout · 17B-16E · Early fusion · 1 of 16](../diagrams/llama-4.svg)](../diagrams/llama-4.svg)

## 適合與限制

- **優點**　每次只選一路專家並配合共享路徑，兼顧長文件與多圖輸入。
- **限制**　109B 總量和 17B 啟用量不同，部署時仍要為未選中的專家規劃存放空間。

## 結構與證據

Chunk / global GQA | RoPE + NoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 48 |
| 主線寬度 | 5,120 |
| Q 頭 | 40 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 8,192 |
| 詞表列數 | 202,048 |
| 公告上下文或輸入量級 | 10,000,000 |
| 候選專家 | 16 |
| 每次選取 | 1 |
| 共享專家 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

令第四個注意力層略過位置旋轉。Scout 的分塊限制以短滑窗近似。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-1，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llama-4.py
```

[入口及斷言](../examples/llama-4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [mlx-community/Llama-4-Scout-17B-16E-4bit / config.json](https://huggingface.co/mlx-community/Llama-4-Scout-17B-16E-4bit/blob/main/config.json)
2. [ai.meta.com · llama 4 multimodal intelligence](https://ai.meta.com/blog/llama-4-multimodal-intelligence)
