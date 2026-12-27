[← 全部模型](../README.md)　·　[上一篇](gemma-4.md)　·　[下一篇](qwen-36.md)　·　[研究比較](../docs/survey.md)

# Gemma 4 · 26B-A4B

102　/　2026　/　Google　/　**原始設定或模型卡**

局部 KV 為 8 頭、全域為 2 頭。前饋保有稠密分支，同時加入從 128 個專家選出的 8 條路徑。

## 官方論文與程式

- **論文／技術報告**　[Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770)
- **模型實作**　[Google DeepMind · Gemma 共用實作](https://github.com/google-deepmind/gemma)
- **原廠模型**　[google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemma-4-moe.py)

[![Gemma 4 · 26B-A4B · Dense plus 8 of 128](../diagrams/gemma-4-moe.svg)](../diagrams/gemma-4-moe.svg)

## 適合與限制

- **優點**　活躍路由只含部分專家，仍留有每個位置都經過的稠密變換。
- **限制**　估成本時得同時計入兩個前饋分支，不能把專家比例直接換成 FLOPs。

## 結構與證據

Local / global GQA | proportional RoPE | GeGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 30 |
| 主線寬度 | 2,816 |
| Q 頭 | 16 |
| 局部 KV 頭 | 8 |
| 局部每頭寬度 | 256 |
| 每專家中間維度 | 704 |
| 詞表列數 | 262,144 |
| 位置欄位 | 262,144 |
| 候選專家 | 128 |
| 每次選取 | 8 |
| 局部視窗 | 1,024 |
| 全域 KV 頭 | 2 |
| 全域每頭寬度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

在分支入口與回到殘差前都做正規化。用短視窗觀察不同可見範圍，保留代表性局部和全域順序。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 4,194,304 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gemma-4-moe.py
```

[入口及斷言](../examples/gemma-4-moe.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [google/gemma-4-26B-A4B-it / config.json](https://huggingface.co/google/gemma-4-26B-A4B-it/blob/main/config.json)
2. [huggingface.co · gemma4](https://huggingface.co/blog/gemma4)
