[← 全部模型](../README.md)　·　[上一篇](gpt-j.md)　·　[下一篇](palm.md)　·　[研究比較](../docs/survey.md)

# GPT-NeoX · 20B

013　/　2022　/　EleutherAI　/　**原始設定或模型卡**

44 層中各自平行處理注意力和 MLP，兩支可分別正規化，並旋轉每頭的四分之一通道。

## 官方論文與程式

- **論文／技術報告**　[GPT-NeoX-20B: An Open-Source Autoregressive Language Model](https://arxiv.org/abs/2204.06745)
- **訓練框架**　[EleutherAI · GPT-NeoX](https://github.com/EleutherAI/gpt-neox)
- **原廠模型**　[EleutherAI/gpt-neox-20b](https://huggingface.co/EleutherAI/gpt-neox-20b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-neox.py)

[![GPT-NeoX · 20B · Parallel residual paths](../diagrams/gpt-neox.svg)](../diagrams/gpt-neox.svg)

## 適合與限制

- **優點**　公開的大型稠密模型可作為張量平行與部分旋轉的研究基線。
- **限制**　完整 64 組 KV 會隨批次和長度一起放大，單機服務成本高。

## 結構與證據

MHA | 25% RoPE | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 44 |
| 主線寬度 | 6,144 |
| Q 頭 | 64 |
| KV 頭 | 64 |
| 每頭寬度 | 96 |
| 中間維度 | 24,576 |
| 詞表列數 | 50,432 |
| 位置欄位 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

注意力和前饋分支從同一個主線張量出發，計算後才一起加回。測試只重現資料依賴，沒有模擬兩張 GPU 同步執行。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 12,582,912 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gpt-neox.py
```

[入口及斷言](../examples/gpt-neox.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [EleutherAI/gpt-neox-20b / config.json](https://huggingface.co/EleutherAI/gpt-neox-20b/blob/main/config.json)
