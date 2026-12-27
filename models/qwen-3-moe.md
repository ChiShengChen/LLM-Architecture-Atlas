[← 全部模型](../README.md)　·　[上一篇](qwen-3.md)　·　[下一篇](ernie-45.md)　·　[研究比較](../docs/survey.md)

# Qwen3 · 235B-A22B

066　/　2025　/　Alibaba　/　**原始設定或模型卡**

64 個查詢頭共用 4 組 KV，128 個專家選 8 個。22B 描述每個 token 的啟用規模。

## 官方論文與程式

- **論文／技術報告**　[Qwen3 Technical Report](https://arxiv.org/abs/2505.09388)
- **官方專案**　[QwenLM · Qwen 系列共用專案](https://github.com/QwenLM/Qwen3)
- **原廠模型**　[Qwen/Qwen3-235B-A22B](https://huggingface.co/Qwen/Qwen3-235B-A22B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-3-moe.py)

[![Qwen3 · 235B-A22B · 94 routed layers](../diagrams/qwen-3-moe.svg)](../diagrams/qwen-3-moe.svg)

## 適合與限制

- **優點**　可獨立研究高度分組的注意力與細粒度路由如何共同縮減每步工作量。
- **限制**　94 層具有長串行依賴，低啟用比例並不保證低首字延遲。

## 結構與證據

QK-norm GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 94 |
| 主線寬度 | 4,096 |
| Q 頭 | 64 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 1,536 |
| 詞表列數 | 151,936 |
| 位置欄位 | 40,960 |
| 候選專家 | 128 |
| 每次選取 | 8 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-3-moe.py
```

[入口及斷言](../examples/qwen-3-moe.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3-235B-A22B / config.json](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/main/config.json)
