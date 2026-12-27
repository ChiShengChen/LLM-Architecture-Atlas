[← 全部模型](../README.md)　·　[上一篇](qwen-2.md)　·　[下一篇](llama-31.md)　·　[研究比較](../docs/survey.md)

# Gemma 2 · 9B

046　/　2024　/　Google　/　**原廠資料＋轉換設定**

每個子層進出都正規化，4,096 局部視窗與全域注意力交替，另限制部分 logits 的幅度。

## 官方論文與程式

- **論文／技術報告**　[Gemma 2: Improving Open Language Models at a Practical Size](https://arxiv.org/abs/2408.00118)
- **模型實作**　[Google DeepMind · Gemma 共用實作](https://github.com/google-deepmind/gemma)
- **原廠模型**　[google/gemma-2-9b](https://huggingface.co/google/gemma-2-9b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemma-2.py)

[![Gemma 2 · 9B · Local and global · 1 to 1](../diagrams/gemma-2.svg)](../diagrams/gemma-2.svg)

## 適合與限制

- **優點**　每隔一層即可取得全域資訊，不必每層都讀完整序列。
- **限制**　全域層依然隨序列增長，若評估忽略 softcap 也會改變極端分數的分布。

## 結構與證據

Alternating GQA | RoPE | GeGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 42 |
| 主線寬度 | 3,584 |
| Q 頭 | 16 |
| KV 頭 | 8 |
| 每頭寬度 | 256 |
| 中間維度 | 14,336 |
| 詞表列數 | 256,000 |
| 位置欄位 | 8,192 |
| 局部視窗 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

在分支入口與回到殘差前都做正規化。用短視窗觀察不同可見範圍，保留代表性局部和全域順序。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 4,194,304 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gemma-2.py
```

[入口及斷言](../examples/gemma-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [unsloth/gemma-2-9b / config.json](https://huggingface.co/unsloth/gemma-2-9b/blob/main/config.json)
