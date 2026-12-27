[← 全部模型](../README.md)　·　[上一篇](qwen-35.md)　·　[下一篇](gemma-4-moe.md)　·　[研究比較](../docs/survey.md)

# Gemma 4 · 31B IT

101　/　2026　/　Google　/　**原始設定或模型卡**

局部頭寬 256、16 組 KV。全域頭寬 512、4 組 KV，並共用鍵值投影。五個局部層搭配一個全域層。

## 官方論文與程式

- **論文／技術報告**　[Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770)
- **模型實作**　[Google DeepMind · Gemma 共用實作](https://github.com/google-deepmind/gemma)
- **原廠模型**　[google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemma-4.py)

[![Gemma 4 · 31B IT · Local KV 16 · global KV 4](../diagrams/gemma-4.svg)](../diagrams/gemma-4.svg)

## 適合與限制

- **優點**　能把短距與遠距的儲存及投影預算分開調整，且全域分支能重用鍵值。
- **限制**　整網使用同一頭寬與 KV 頭數會算錯記憶體，局部層也不能誤用全域旋轉比例。

## 結構與證據

Local / global GQA | proportional RoPE | GeGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 60 |
| 主線寬度 | 5,376 |
| Q 頭 | 32 |
| 局部 KV 頭 | 16 |
| 局部每頭寬度 | 256 |
| 中間維度 | 21,504 |
| 詞表列數 | 262,144 |
| 位置欄位 | 262,144 |
| 局部視窗 | 1,024 |
| 全域 KV 頭 | 4 |
| 全域每頭寬度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

在分支入口與回到殘差前都做正規化。用短視窗觀察不同可見範圍，保留代表性局部和全域順序。 非文字輸入只用三個合成特徵，不含真實感知塔。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gemma-4.py
```

[入口及斷言](../examples/gemma-4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [google/gemma-4-31B-it / config.json](https://huggingface.co/google/gemma-4-31B-it/blob/main/config.json)
2. [huggingface.co · gemma4](https://huggingface.co/blog/gemma4)
