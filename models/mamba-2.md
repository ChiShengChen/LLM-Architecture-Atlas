[← 全部模型](../README.md)　·　[上一篇](deepseek-v2.md)　·　[下一篇](qwen-2.md)　·　[研究比較](../docs/survey.md)

# Mamba-2 · 2.7B

044　/　2024　/　State Spaces　/　**原始設定或模型卡**

狀態空間對偶性允許在區塊內使用矩陣乘法，在區塊間傳遞遞迴狀態。

## 官方論文與程式

- **論文／技術報告**　[Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](https://arxiv.org/abs/2405.21060)
- **模型實作**　[state-spaces · mamba2.py](https://github.com/state-spaces/mamba/blob/main/mamba_ssm/modules/mamba2.py)
- **原廠模型**　[state-spaces/mamba2-2.7b](https://huggingface.co/state-spaces/mamba2-2.7b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mamba-2.py)

[![Mamba-2 · 2.7B · Structured state space duality](../diagrams/mamba-2.svg)](../diagrams/mamba-2.svg)

## 適合與限制

- **優點**　同一個線性變換能用掃描與下三角矩陣兩種方式驗算，利於檢查數值等價。
- **限制**　展開完整下三角矩陣會耗費平方空間，長序列需要分塊核心。

## 結構與證據

SSD mixer | causal conv | SiLU gate

| 欄位 | 數值 |
|---|---:|
| 層數 | 64 |
| 主線寬度 | 2,560 |
| 詞表列數 | 50,277 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

比較局部卷積與後續狀態傳遞。第一代只保留小型選擇掃描，第二代展開單頭 SSD 下三角矩陣，沒有硬體優化。

```bash
python examples/mamba-2.py
```

[入口及斷言](../examples/mamba-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [state-spaces/mamba2-2.7b / config.json](https://huggingface.co/state-spaces/mamba2-2.7b/blob/main/config.json)
