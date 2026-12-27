[← 全部模型](../README.md)　·　[上一篇](nanbeige-42.md)　·　[下一篇](glm-53.md)　·　[研究比較](../docs/survey.md)

# Mistral Large 4 · 1T-A52B

107　/　2026　/　Mistral AI　/　**原始設定或模型卡**

72 層主幹使用 512 維 KV 潛在向量，索引預算 2,048 個位置，部分層重用選取結果。

## 官方論文與程式

- **論文／技術報告**　[Mistral Large 4 · Technical Report](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf)
- **使用範例**　[Mistral AI · vLLM 啟動和 Python 請求](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B#vllm-recommended)
- **原廠模型**　[mistralai/Mistral-Large-4-1T-A52B](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)

原廠列出 vLLM 部署與 Python 請求方式。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mistral-large-4.py)

[![Mistral Large 4 · 1T-A52B · Shared candidate selection](../diagrams/mistral-large-4.svg)](../diagrams/mistral-large-4.svg)

## 適合與限制

- **優點**　多層共用候選能分攤索引成本，同時保留專家路由的容量。
- **限制**　共用集合也讓不同深度可能錯過不同證據，評估要和逐層重選的基線對照。

## 結構與證據

DSA + MLA | RoPE + NoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 72 |
| 主線寬度 | 6,144 |
| Q 頭 | 64 |
| 每專家中間維度 | 6,144 |
| 詞表列數 | 204,800 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 128 |
| 每次選取 | 4 |
| 共享專家 | 1 |
| 稠密前綴層數 | 1 |
| KV 潛在維度 | 512 |
| 索引預算 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先以小型索引投影選兩個可見位置，再用 MLA 內容分數加權。教學版保留稠密分數矩陣，不能測稀疏加速。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-4，候選專家池縮到 8 個，使用簡化 softmax 路由。

```bash
python examples/mistral-large-4.py
```

[入口及斷言](../examples/mistral-large-4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [mistralai/Mistral-Large-4-1T-A52B / config.json](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/config.json)
