[← 全部模型](../README.md)　·　[上一篇](gemini-3.md)　·　[下一篇](nanbeige-41.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/kimi25.md)

# Kimi K2.5

098　/　2026　/　Moonshot　/　**原始設定或模型卡**

視覺編碼器先轉成可銜接語言的特徵，文字部分保留 K2 的 61 層與 384 個路由專家。

## 官方論文與程式

- **論文／技術報告**　[Kimi K2.5: Visual Agentic Intelligence](https://arxiv.org/abs/2602.02276)
- **模型實作**　[Moonshot · modeling_kimi_k25.py](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/modeling_kimi_k25.py)
- **原廠模型**　[moonshotai/Kimi-K2.5](https://huggingface.co/moonshotai/Kimi-K2.5)
- **官方專案**　[Moonshot · Kimi K2.5](https://github.com/MoonshotAI/Kimi-K2.5)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/kimi-k25.py)

[![Kimi K2.5 · Vision encoder plus K2](../diagrams/kimi-k25.svg)](../diagrams/kimi-k25.svg)

## 適合與限制

- **優點**　可利用影像或畫面序列解答文件與介面問題，並保留文字分支的潛在快取。
- **限制**　多模態處理增加視覺編碼及序列占用，純文字測試看不到這筆延遲。

## 結構與證據

MLA | decoupled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 61 |
| 主線寬度 | 7,168 |
| Q 頭 | 64 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 163,840 |
| 位置欄位 | 262,144 |
| 候選專家 | 384 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 1 |
| KV 潛在維度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/kimi-k25.py
```

[入口及斷言](../examples/kimi-k25.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [moonshotai/Kimi-K2.5 / config.json](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/config.json)
