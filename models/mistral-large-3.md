[← 全部模型](../README.md)　·　[上一篇](deepseek-v32.md)　·　[下一篇](nemotron-3-nano.md)　·　[研究比較](../docs/survey.md)

# Mistral Large 3 · 675B

081　/　2025　/　Mistral AI　/　**原始設定或模型卡**

公開 params.json 列出三層稠密前綴、512 維 KV 潛在表示及 4 個路由分支。位置欄位和產品上限分開解讀。

## 官方論文與程式

- **技術文件**　[Mistral Large 3 25.12 · Technical Documentation for Downstream Providers](https://legal.mistral.ai/documents/Mistral%20Large%203%20-%20Technical%20Documentation%20for%20Downstream%20Providers.pdf)
- **使用範例**　[Mistral AI · 推論指令與範例](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512)
- **原廠模型**　[mistralai/Mistral-Large-3-675B-Instruct-2512](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512)

範例取自原廠模型頁，執行時使用第三方推論框架。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mistral-large-3.py)

[![Mistral Large 3 · 675B · 128 routed experts · 4 active](../diagrams/mistral-large-3.svg)](../diagrams/mistral-large-3.svg)

## 適合與限制

- **優點**　能與同為 MLA 的 DeepSeek-V3 比較不同路由寬度，以及每專家的中間維度。
- **限制**　兩者同時改變專家數與單支大小，不能僅根據被啟用的分支數判定成本。

## 結構與證據

MLA | decoupled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 61 |
| 主線寬度 | 7,168 |
| Q 頭 | 128 |
| 每專家中間維度 | 4,096 |
| 詞表列數 | 131,072 |
| 位置欄位 | 294,912 |
| 候選專家 | 128 |
| 每次選取 | 4 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |
| KV 潛在維度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-4，候選專家池縮到 8 個，使用簡化 softmax 路由。

```bash
python examples/mistral-large-3.py
```

[入口及斷言](../examples/mistral-large-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [mistralai/Mistral-Large-3-675B-Instruct-2512 / params.json](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512/blob/main/params.json)
2. [mistral.ai · mistral 3](https://mistral.ai/news/mistral-3)
