[← 全部模型](../README.md)　·　[上一篇](yi.md)　·　[下一篇](mixtral.md)　·　[研究比較](../docs/survey.md)

# DeepSeek LLM · 7B

028　/　2023　/　DeepSeek　/　**原始設定或模型卡**

此版是 30 層稠密主幹，32 頭查詢對應 32 頭 KV，保留作後續 DeepSeekMoE 的比較點。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek LLM: Scaling Open-Source Language Models with Longtermism](https://arxiv.org/abs/2401.02954)
- **官方專案**　[DeepSeek · DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)
- **原廠模型**　[deepseek-ai/deepseek-llm-7b-base](https://huggingface.co/deepseek-ai/deepseek-llm-7b-base)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-llm.py)

[![DeepSeek LLM · 7B · Dense predecessor to MoE](../diagrams/deepseek-llm.svg)](../diagrams/deepseek-llm.svg)

## 適合與限制

- **優點**　每個 token 走同一組前饋變換，易於量測每層延遲和記憶體。
- **限制**　無稀疏路由，擴大前饋容量時每個 token 也得執行增加的計算。

## 結構與證據

MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 30 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 11,008 |
| 詞表列數 | 102,400 |
| 位置欄位 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/deepseek-llm.py
```

[入口及斷言](../examples/deepseek-llm.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/deepseek-llm-7b-base / config.json](https://huggingface.co/deepseek-ai/deepseek-llm-7b-base/blob/main/config.json)
