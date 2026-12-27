[← 全部模型](../README.md)　·　[上一篇](nanbeige-41.md)　·　[下一篇](gemma-4.md)　·　[研究比較](../docs/survey.md)

# Qwen3.5 · 35B-A3B

100　/　2026　/　Alibaba　/　**原始設定或模型卡**

文字主幹每組放三層 Gated DeltaNet 和一層門控注意力，各接 MoE。視覺塔另計。

## 官方論文與程式

- **技術文章**　[Qwen3.5 · 原生多模態智能體](https://qwen.ai/blog?id=qwen3.5)
- **官方專案**　[QwenLM · Next、3.5、3.6 系列共用專案](https://github.com/QwenLM/Qwen3.8)
- **原廠模型**　[Qwen/Qwen3.5-35B-A3B](https://huggingface.co/Qwen/Qwen3.5-35B-A3B)

延伸資料中的 Gated Delta Networks 論文說明採用的方法。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-35.py)

[![Qwen3.5 · 35B-A3B · 10 groups of 3 plus 1](../diagrams/qwen-35.svg)](../diagrams/qwen-35.svg)

## 適合與限制

- **優點**　只有十層採完整歷史注意力，能替多圖長輸入保留更多快取空間。
- **限制**　線性層的 QK 與 V 頭數不同，不能把表列的 16 對 2 全域頭數套入所有層。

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
python examples/qwen-35.py
```

[入口及斷言](../examples/qwen-35.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3.5-35B-A3B / config.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/config.json)
2. [arXiv · 2412.06464](https://arxiv.org/abs/2412.06464)
