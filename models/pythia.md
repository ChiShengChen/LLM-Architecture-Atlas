[← 全部模型](../README.md)　·　[上一篇](gpt-35.md)　·　[下一篇](llama.md)　·　[研究比較](../docs/survey.md)

# Pythia · 6.9B

019　/　2023　/　EleutherAI　/　**原始設定或模型卡**

在同一寬度與資料順序下比較不同訓練步的表示。注意力與前饋採平行殘差。

## 官方論文與程式

- **論文／技術報告**　[Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling](https://arxiv.org/abs/2304.01373)
- **官方專案**　[EleutherAI · Pythia](https://github.com/EleutherAI/pythia)
- **原廠模型**　[EleutherAI/pythia-6.9b](https://huggingface.co/EleutherAI/pythia-6.9b)
- **訓練框架**　[EleutherAI · GPT-NeoX](https://github.com/EleutherAI/gpt-neox)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/pythia.py)

[![Pythia · 6.9B · Checkpoint comparison](../diagrams/pythia.svg)](../diagrams/pythia.svg)

## 適合與限制

- **優點**　提供不同訓練步的檢查點，能追蹤特徵何時形成。
- **限制**　2,048 位置與基礎續寫目標限制了長對話評估，跨步比較也要固定 tokenizer。

## 結構與證據

MHA | 25% RoPE | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 16,384 |
| 詞表列數 | 50,432 |
| 位置欄位 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

注意力和前饋分支從同一個主線張量出發，計算後才一起加回。測試只重現資料依賴，沒有模擬兩張 GPU 同步執行。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/pythia.py
```

[入口及斷言](../examples/pythia.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [EleutherAI/pythia-6.9b / config.json](https://huggingface.co/EleutherAI/pythia-6.9b/blob/main/config.json)
