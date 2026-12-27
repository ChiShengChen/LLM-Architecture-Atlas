[← 全部模型](../README.md)　·　[上一篇](glm-54.md)　·　[下一篇](qwen-4.md)　·　[研究比較](../docs/survey.md)

# Kimi K3.1 Pro

113　/　2026　/　Moonshot　/　**原始設定或模型卡**

保留 K3 的 69 加 24 層配置，將全域路徑換成帶索引的稀疏讀取，每次最多選 2,048 個位置。

## 官方論文與程式

- **技術文章**　[Kimi K3.1 Pro · Advancing Open Intelligence](https://www.kimi.com/en/blog/kimi-k3-1-pro)
- **部分實作**　[Moonshot · K3.1 Pro 編碼程式 encoding_k3.py](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/encoding_k3.py)
- **原廠模型**　[moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
- **家族實作**　[K3 基座 · modeling_kimi_k3.py](https://huggingface.co/moonshotai/Kimi-K3/blob/main/modeling_kimi_k3.py)

原廠編碼程式對應 3.1 Pro。另列 K3 的實作作為對照，不視為 3.1 的完整實作。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/kimi-k31.py)

[![Kimi K3.1 Pro · 69 KDA + 24 gated DSA](../diagrams/kimi-k31.svg)](../diagrams/kimi-k31.svg)

## 適合與限制

- **優點**　可和 K3 並排檢查相近骨架下，稀疏選取能省下多少主注意力讀取。
- **限制**　索引召回率限制最後可讀的候選集合，長文件需要分開測試證據召回與回答正確率。

## 結構與證據

KDA / gated DSA | state + NoPE | SiTU

| 欄位 | 數值 |
|---|---:|
| 層數 | 93 |
| 主線寬度 | 7,168 |
| 注意力分支 Q 頭 | 96 |
| 每專家中間維度 | 3,072 |
| 詞表列數 | 163,840 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 896 |
| 每次選取 | 16 |
| 共享專家 | 2 |
| 稠密前綴層數 | 1 |
| KV 潛在維度 | 512 |
| 索引預算 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先跑逐通道差分狀態，再進行簡化的潛在稀疏讀取。以單路殘差與近似門控取代 AttnRes 及 SiTU。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-16，候選專家池縮到 32 個，使用簡化 softmax 路由。

```bash
python examples/kimi-k31.py
```

[入口及斷言](../examples/kimi-k31.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [moonshotai/Kimi-K3.1-Pro / config.json](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/config.json)
