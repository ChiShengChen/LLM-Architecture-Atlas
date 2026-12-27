[← 全部模型](../README.md)　·　[上一篇](opt.md)　·　[下一篇](instructgpt.md)　·　[研究比較](../docs/survey.md)

# BLOOM · 176B

016　/　2022　/　BigScience　/　**原始設定或模型卡**

每個頭對遠距位置加不同的線性分數偏置，嵌入後還有 LayerNorm。

## 官方論文與程式

- **論文／技術報告**　[BLOOM: A 176B-Parameter Open-Access Multilingual Language Model](https://arxiv.org/abs/2211.05100)
- **訓練框架**　[BigScience · Megatron-DeepSpeed](https://github.com/bigscience-workshop/Megatron-DeepSpeed)
- **原廠模型**　[bigscience/bloom](https://huggingface.co/bigscience/bloom)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/bloom.py)

[![BLOOM · 176B · Head-specific distance slopes](../diagrams/bloom.svg)](../diagrams/bloom.svg)

## 適合與限制

- **優點**　無須為每個位置另存嵌入向量，跨語言詞表可共用一個生成主幹。
- **限制**　固定斜率會降低遠距項目的先驗分數，250,880 列詞表也讓輸出層很大。

## 結構與證據

MHA | ALiBi | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 70 |
| 主線寬度 | 14,336 |
| Q 頭 | 112 |
| KV 頭 | 112 |
| 每頭寬度 | 128 |
| 詞表列數 | 250,880 |
| 公告上下文或輸入量級 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先正規化再進入因果注意力與前饋分支。以末端擾動驗證沒有未來資訊洩漏。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 29,360,128 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/bloom.py
```

[入口及斷言](../examples/bloom.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [bigscience/bloom / config.json](https://huggingface.co/bigscience/bloom/blob/main/config.json)
