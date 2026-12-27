[← 全部模型](../README.md)　·　[上一篇](phi-3.md)　·　[下一篇](mamba-2.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V2

043　/　2024　/　DeepSeek　/　**原始設定或模型卡**

將內容壓進一個 512 維潛在向量，位置鍵另外保存。只有第一層使用稠密 FFN。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434)
- **模型實作**　[DeepSeek · modeling_deepseek.py](https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/main/modeling_deepseek.py)
- **原廠模型**　[deepseek-ai/DeepSeek-V2](https://huggingface.co/deepseek-ai/DeepSeek-V2)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-v2.py)

[![DeepSeek-V2 · Latent KV plus position key](../diagrams/deepseek-v2.svg)](../diagrams/deepseek-v2.svg)

## 適合與限制

- **優點**　歷史快取可保存壓縮表示，避開逐頭儲存完整 K、V。
- **限制**　直接將潛在向量全展開再快取會失去主要空間優勢，還須處理額外投影。

## 結構與證據

MLA | decoupled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 60 |
| 主線寬度 | 5,120 |
| Q 頭 | 128 |
| 每專家中間維度 | 1,536 |
| 詞表列數 | 102,400 |
| 位置欄位 | 163,840 |
| 候選專家 | 160 |
| 每次選取 | 6 |
| 共享專家 | 2 |
| 稠密前綴層數 | 1 |
| KV 潛在維度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-v2.py
```

[入口及斷言](../examples/deepseek-v2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-V2 / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/main/config.json)
