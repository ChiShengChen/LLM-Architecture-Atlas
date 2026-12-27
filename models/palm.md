[← 全部模型](../README.md)　·　[上一篇](gpt-neox.md)　·　[下一篇](opt.md)　·　[研究比較](../docs/survey.md)

# PaLM · 540B

014　/　2022　/　Google　/　**論文或局部披露**

每個頭寬 256，48 個查詢共用一組 K、V。注意力與 SwiGLU 分支平行，兩支結果加回主幹。

## 官方論文與程式

- **論文／技術報告**　[PaLM: Scaling Language Modeling with Pathways](https://arxiv.org/abs/2204.02311)
- **Python SDK**　[Google · 早期生成式 AI SDK（已停止維護）](https://github.com/google-gemini/deprecated-generative-ai-python)

這份 SDK 屬於早期 API 生態，無法用它重現論文中的 540B 訓練或推論。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/palm.py)

[![PaLM · 540B · 48 queries share one KV](../diagrams/palm.svg)](../diagrams/palm.svg)

## 適合與限制

- **優點**　與 48 組同寬 KV 相比，單層快取的 K、V 元素數縮至四十八分之一。
- **限制**　查詢頭數仍有 48，快取縮小無法等比例降低算術量，540B 權重也未開放。

## 結構與證據

MQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 118 |
| 主線寬度 | 18,432 |
| Q 頭 | 48 |
| KV 頭 | 1 |
| 每頭寬度 | 256 |
| 中間維度 | 73,728 |
| 公告上下文或輸入量級 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

注意力和前饋分支從同一個主線張量出發，計算後才一起加回。測試只重現資料依賴，沒有模擬兩張 GPU 同步執行。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 524,288 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/palm.py
```

[入口及斷言](../examples/palm.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。
