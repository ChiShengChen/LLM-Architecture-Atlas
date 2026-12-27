[← 全部模型](../README.md)　·　[上一篇](llama-4.md)　·　[下一篇](qwen-3-moe.md)　·　[研究比較](../docs/survey.md)

# Qwen3 · 8B

065　/　2025　/　Alibaba　/　**原始設定或模型卡**

對每頭查詢和鍵做尺度控制。40,960 是配置位置欄位，模型卡另列原生 32,768 與 YaRN 延伸用法。

## 官方論文與程式

- **論文／技術報告**　[Qwen3 Technical Report](https://arxiv.org/abs/2505.09388)
- **官方專案**　[QwenLM · Qwen 系列共用專案](https://github.com/QwenLM/Qwen3)
- **原廠模型**　[Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-3.py)

[![Qwen3 · 8B · 32 queries with QK norm](../diagrams/qwen-3.svg)](../diagrams/qwen-3.svg)

## 適合與限制

- **優點**　同一檢查點可切換思考模式，便於比較解題與輸出長度的交換。
- **限制**　若忘了固定聊天模板、思考開關及輸出預算，測到的差距會混入推論策略。

## 結構與證據

QK-norm GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 36 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 12,288 |
| 詞表列數 | 151,936 |
| 位置欄位 | 40,960 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-3.py
```

[入口及斷言](../examples/qwen-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3-8B / config.json](https://huggingface.co/Qwen/Qwen3-8B/blob/main/config.json)
