[← 全部模型](../README.md)　·　[上一篇](qwen-38.md)　·　[下一篇](muse-spark-open.md)　·　[研究比較](../docs/survey.md)

# Kimi K3

110　/　2026　/　Moonshot　/　**原始設定或模型卡**

在 93 層內安排 69 個 KDA 和 24 個門控 MLA 層，另用 AttnRes 跨層混合，再把專家路由搬進潛在空間。

## 官方論文與程式

- **論文／技術報告**　[Kimi K3 · Technical Report](https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf)
- **模型實作**　[Moonshot · modeling_kimi_k3.py](https://huggingface.co/moonshotai/Kimi-K3/blob/main/modeling_kimi_k3.py)
- **原廠模型**　[moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)
- **官方專案**　[Moonshot · Kimi K3](https://github.com/MoonshotAI/Kimi-K3)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/kimi-k3.py)

[![Kimi K3 · 69 KDA + 24 gated MLA](../diagrams/kimi-k3.svg)](../diagrams/kimi-k3.svg)

## 適合與限制

- **優點**　同一模型能同時保留時間狀態和跨深度訊息，只有部分層需要查全域記憶。
- **限制**　時間狀態、跨層注意與大型專家庫都消耗資源，單看 24 個全域層容易低估總需求。

## 結構與證據

KDA / gated MLA | state + NoPE | SiTU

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

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用逐通道遺忘控制矩陣狀態，取三層遞迴加一層潛在讀取。未展開 AttnRes 或專屬核函數。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-16，候選專家池縮到 32 個，使用簡化 softmax 路由。

```bash
python examples/kimi-k3.py
```

[入口及斷言](../examples/kimi-k3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [moonshotai/Kimi-K3 / config.json](https://huggingface.co/moonshotai/Kimi-K3/blob/main/config.json)
