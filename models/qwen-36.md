[← 全部模型](../README.md)　·　[上一篇](gemma-4-moe.md)　·　[下一篇](deepseek-v4.md)　·　[研究比較](../docs/survey.md)

# Qwen3.6 · 35B-A3B

103　/　2026　/　Alibaba　/　**原始設定或模型卡**

沿用四十層混合結構與 8 個路由加 1 個共享專家。把版本差異與拓撲差異分開記錄。

## 官方論文與程式

- **技術文章**　[Qwen3.6 · 35B-A3B](https://qwen.ai/blog?id=qwen3.6-35b-a3b)
- **官方專案**　[QwenLM · Next、3.5、3.6 系列共用專案](https://github.com/QwenLM/Qwen3.8)
- **原廠模型**　[Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-36.py)

[![Qwen3.6 · 35B-A3B · Shared geometry with 3.5](../diagrams/qwen-36.svg)](../diagrams/qwen-36.svg)

## 適合與限制

- **優點**　主幹維度和 3.5 對齊，可共用形狀測試並比較後訓練帶來的行為變化。
- **限制**　架構圖本身無法證明任務品質提升，還需固定工具、提示和計算預算。

## 結構與證據

Gated DeltaNet / GQA | partial MRoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 40 |
| 主線寬度 | 2,048 |
| 注意力分支 Q 頭 | 16 |
| 注意力分支 KV 頭 | 2 |
| 注意力分支 每頭寬度 | 256 |
| 每專家中間維度 | 512 |
| 詞表列數 | 248,320 |
| 位置欄位 | 262,144 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

計算三次門控差分矩陣狀態更新路徑，再接一層顯式注意力。未實作業界的分塊掃描核心。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-36.py
```

[入口及斷言](../examples/qwen-36.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3.6-35B-A3B / config.json](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/config.json)
