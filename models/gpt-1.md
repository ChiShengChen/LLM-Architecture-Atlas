[← 全部模型](../README.md)　·　[上一篇](claude-haiku-55.md)　·　[下一篇](bert.md)　·　[研究比較](../docs/survey.md)

# GPT-1

001　/　2018　/　OpenAI　/　**原始設定或模型卡**

先把子層輸出加回主幹，再做 LayerNorm。檢查第一個位置時，右側字詞必須完全不可見。

## 官方論文與程式

- **論文／技術報告**　[Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
- **模型實作**　[OpenAI · train.py](https://github.com/openai/finetune-transformer-lm/blob/master/train.py)
- **轉換／託管權重**　[openai-community/openai-gpt](https://huggingface.co/openai-community/openai-gpt)
- **官方專案**　[OpenAI · finetune-transformer-lm](https://github.com/openai/finetune-transformer-lm)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-1.py)

[![GPT-1 · 12-layer causal decoder](../diagrams/gpt-1.svg)](../diagrams/gpt-1.svg)

## 適合與限制

- **優點**　同一個單向主幹能接續寫及有標籤的任務頭，適合重做預訓練到微調的對照。
- **限制**　512 個位置很快就被長文占滿，截斷還會改變分類頭能看見的內容。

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
| 詞表列數 | 40,478 |
| 位置欄位 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

在殘差相加後套用 LayerNorm。改動序列末端，觀察前面位置的輸出。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,572,864 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gpt-1.py
```

[入口及斷言](../examples/gpt-1.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [openai-community/openai-gpt / config.json](https://huggingface.co/openai-community/openai-gpt/blob/main/config.json)
