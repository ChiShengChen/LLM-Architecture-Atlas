[← 全部模型](../README.md)　·　[上一篇](bert.md)　·　[下一篇](transformer-xl.md)　·　[研究比較](../docs/survey.md)

# GPT-2 · small

003　/　2019　/　OpenAI　/　**原始設定或模型卡**

對照 GPT-1，LayerNorm 移到兩個子層的入口，堆疊頂部另有一次 LayerNorm。

## 官方論文與程式

- **論文／技術報告**　[Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
- **模型實作**　[OpenAI · src/model.py](https://github.com/openai/gpt-2/blob/master/src/model.py)
- **轉換／託管權重**　[openai-community/gpt2](https://huggingface.co/openai-community/gpt2)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-2.py)

[![GPT-2 · small · Pre-LN and final LayerNorm](../diagrams/gpt-2.svg)](../diagrams/gpt-2.svg)

## 適合與限制

- **優點**　殘差主線可以直接穿過多層，1,024 個位置也容得下更長的示例。
- **限制**　所有頭都保存自己的 K、V，增加序列長度會同時放大快取及預填成本。

## 結構與證據

MHA | learned | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 12 |
| 主線寬度 | 768 |
| Q 頭 | 12 |
| KV 頭 | 12 |
| 每頭寬度 | 64 |
| 中間維度 | 3,072 |
| 詞表列數 | 50,257 |
| 位置欄位 | 1,024 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先正規化再進入因果注意力與前饋分支。以末端擾動驗證沒有未來資訊洩漏。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gpt-2.py
```

[入口及斷言](../examples/gpt-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [openai-community/gpt2 / config.json](https://huggingface.co/openai-community/gpt2/blob/main/config.json)
