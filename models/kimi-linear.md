[← 全部模型](../README.md)　·　[上一篇](minimax-m2.md)　·　[下一篇](deepseek-v32.md)　·　[研究比較](../docs/survey.md)

# Kimi Linear · 48B-A3B

079　/　2025　/　Moonshot　/　**原始設定或模型卡**

20 個 Kimi Delta Attention 層做逐通道遺忘，7 個全域層採潛在注意力，包括最後一層。

## 官方論文與程式

- **論文／技術報告**　[Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692)
- **模型實作**　[Moonshot · modeling_kimi.py](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct/blob/main/modeling_kimi.py)
- **原廠模型**　[moonshotai/Kimi-Linear-48B-A3B-Instruct](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/kimi-linear.py)

[![Kimi Linear · 48B-A3B · 20 KDA and 7 MLA](../diagrams/kimi-linear.svg)](../diagrams/kimi-linear.svg)

## 適合與限制

- **優點**　可在固定大小狀態和顯式讀回之間分工，並以潛在表示控制全域層快取。
- **限制**　只把 KDA 寫成單一衰減係數會失去逐通道選擇性，兩類層也需分別管理狀態。

## 結構與證據

KDA / MLA | state + latent | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 27 |
| 主線寬度 | 2,304 |
| 注意力分支 Q 頭 | 32 |
| 每專家中間維度 | 1,024 |
| 詞表列數 | 163,840 |
| 公告上下文或輸入量級 | 1,000,000 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 1 |
| KV 潛在維度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用逐通道遺忘控制矩陣狀態，取三層遞迴加一層潛在讀取。未展開 AttnRes 或專屬核函數。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/kimi-linear.py
```

[入口及斷言](../examples/kimi-linear.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [moonshotai/Kimi-Linear-48B-A3B-Instruct / config.json](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct/blob/main/config.json)
