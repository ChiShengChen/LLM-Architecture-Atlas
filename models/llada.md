[← 全部模型](../README.md)　·　[上一篇](deepseek-r1.md)　·　[下一篇](rwkv-7.md)　·　[研究比較](../docs/survey.md)

# LLaDA · 8B Base

061　/　2025　/　GSAI　/　**原始設定或模型卡**

先遮住答案位置，再用雙向網路估計缺失 token，依排程分步保留預測或重新遮罩。

## 官方論文與程式

- **論文／技術報告**　[Large Language Diffusion Models](https://arxiv.org/abs/2502.09992)
- **模型實作**　[ML-GSAI · LLaDA](https://github.com/ML-GSAI/LLaDA)
- **原廠模型**　[GSAI-ML/LLaDA-8B-Base](https://huggingface.co/GSAI-ML/LLaDA-8B-Base)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llada.py)

[![LLaDA · 8B Base · Iterative mask prediction](../diagrams/llada.svg)](../diagrams/llada.svg)

## 適合與限制

- **優點**　同一輪可更新多個位置，能測試左右文共同約束的補全問題。
- **限制**　一次更新會改變其他位置的上下文，難直接沿用自回歸式追加快取。

## 結構與證據

Bidirectional MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 12,288 |
| 詞表列數 | 126,464 |
| 位置欄位 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

遮住一組位置，每輪確定信心最高的一個。檢查遮罩數遞減至零，省略完整擴散排程及重遮罩。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llada.py
```

[入口及斷言](../examples/llada.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [GSAI-ML/LLaDA-8B-Base / config.json](https://huggingface.co/GSAI-ML/LLaDA-8B-Base/blob/main/config.json)
