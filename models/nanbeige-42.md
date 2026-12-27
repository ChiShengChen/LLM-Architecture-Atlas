[← 全部模型](../README.md)　·　[上一篇](minimax-m3.md)　·　[下一篇](mistral-large-4.md)　·　[研究比較](../docs/survey.md)

# Nanbeige 4.2 · 3B

106　/　2026　/　Nanbeige　/　**原始設定或模型卡**

同一組 22 層依序走兩趟，每趟末尾都做 RMSNorm。48 個查詢頭各寬 128，主線只有 3,072 維。3B 是非嵌入參數口徑。

## 官方論文與程式

- **論文／技術報告**　[Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/abs/2607.22083)
- **模型實作**　[Nanbeige · modeling_nanbeige.py](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py)
- **原廠模型**　[Nanbeige/Nanbeige4.2-3B](https://huggingface.co/Nanbeige/Nanbeige4.2-3B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/nanbeige-42.py)

[![Nanbeige 4.2 · 3B · 22 distinct layers · 44 visits](../diagrams/nanbeige-42.svg)](../diagrams/nanbeige-42.svg)

## 適合與限制

- **優點**　第二趟重用同一組參數，以較少獨立權重換取更深的特徵變換。
- **限制**　兩趟仍需 44 次層計算。權重共享不保證不同趟次的 KV 可以共用。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 獨立層數 | 22 |
| 主線寬度 | 3,072 |
| Q 頭 | 48 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 10,752 |
| 詞表列數 | 166,144 |
| 位置欄位 | 262,144 |
| 執行趟數 | 2 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用兩個不同區塊跑兩遍，每遍完成後正規化。另見 labs/loop_depth.py，保留 22 層與實際 Q、KV 頭數，只縮小寬度和詞表。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/nanbeige-42.py
```

[入口及斷言](../examples/nanbeige-42.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

完整深度的[權重共享實驗](../labs/loop_depth.py)會驗證 44 次呼叫、前向等價和反向梯度相加。[推導與結果](../docs/survey.md#loop)

## 其他查核來源

1. [Nanbeige/Nanbeige4.2-3B / config.json](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/config.json)
