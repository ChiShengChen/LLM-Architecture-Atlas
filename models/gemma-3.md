[← 全部模型](../README.md)　·　[上一篇](rwkv-7.md)　·　[下一篇](llama-4.md)　·　[研究比較](../docs/survey.md)

# Gemma 3 · 4B IT

063　/　2025　/　Google　/　**原廠資料＋轉換設定**

以 1,024 的局部視窗為主，每六層週期放入全域層。視覺塔的輸出經投影進入文字序列。

## 官方論文與程式

- **論文／技術報告**　[Gemma 3 Technical Report](https://arxiv.org/abs/2503.19786)
- **模型實作**　[Google DeepMind · Gemma 共用實作](https://github.com/google-deepmind/gemma)
- **原廠模型**　[google/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemma-3.py)

[![Gemma 3 · 4B IT · 5 local per global cycle](../diagrams/gemma-3.svg)](../diagrams/gemma-3.svg)

## 適合與限制

- **優點**　大部分層只看近鄰，讓長文件和圖片共享上下文時減少快取壓力。
- **限制**　注意力視野依層而異，跨圖片和遠文的資訊要到全域層才有直接連結。

## 結構與證據

Local / global GQA | two RoPE scales | GeGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 34 |
| 主線寬度 | 2,560 |
| Q 頭 | 8 |
| KV 頭 | 4 |
| 每頭寬度 | 256 |
| 中間維度 | 10,240 |
| 詞表列數 | 262,208 |
| 位置欄位 | 131,072 |
| 局部視窗 | 1,024 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

在分支入口與回到殘差前都做正規化。用短視窗觀察不同可見範圍，保留代表性局部和全域順序。 非文字輸入只用三個合成特徵，不含真實感知塔。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gemma-3.py
```

[入口及斷言](../examples/gemma-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [unsloth/gemma-3-4b-it / config.json](https://huggingface.co/unsloth/gemma-3-4b-it/blob/main/config.json)
