[← 全部模型](../README.md)　·　[上一篇](llama-31.md)　·　[下一篇](olmo-2.md)　·　[研究比較](../docs/survey.md)

# Qwen2.5 · 7B

048　/　2024　/　Alibaba　/　**原始設定或模型卡**

此基座和 Qwen2 7B 的主要形狀相同。對照時要另記資料與後訓練，並核對基座和指令版的位置設定。

## 官方論文與程式

- **論文／技術報告**　[Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115)
- **官方專案**　[QwenLM · Qwen 系列共用專案](https://github.com/QwenLM/Qwen3)
- **原廠模型**　[Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-25.py)

[![Qwen2.5 · 7B · Same 28-block geometry](../diagrams/qwen-25.svg)](../diagrams/qwen-25.svg)

## 適合與限制

- **優點**　可把形狀固定，用同一套探針比較表徵或檢查點差異。
- **限制**　設定表相同無法推導中文或程式能力相同，這需要權重與任務實測。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 28 |
| 主線寬度 | 3,584 |
| Q 頭 | 28 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 中間維度 | 18,944 |
| 詞表列數 | 152,064 |
| 位置欄位 | 131,072 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-25.py
```

[入口及斷言](../examples/qwen-25.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen2.5-7B / config.json](https://huggingface.co/Qwen/Qwen2.5-7B/blob/main/config.json)
