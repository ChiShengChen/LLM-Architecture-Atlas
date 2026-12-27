[← 全部模型](../README.md)　·　[上一篇](llama-33.md)　·　[下一篇](deepseek-v3.md)　·　[研究比較](../docs/survey.md)

# Phi-4 · 14B

051　/　2024　/　Microsoft　/　**原始設定或模型卡**

文字版把查詢頭增加至 40，卻只保留 10 組 KV。對照 Phi-3 Mini 時先計算每個位置的快取。

## 官方論文與程式

- **論文／技術報告**　[Phi-4 Technical Report](https://arxiv.org/abs/2412.08905)
- **使用範例**　[Microsoft · PhiCookBook](https://github.com/microsoft/PhiCookBook)
- **原廠模型**　[microsoft/phi-4](https://huggingface.co/microsoft/phi-4)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/phi-4.py)

[![Phi-4 · 14B · 40 queries · 10 KV groups](../diagrams/phi-4.svg)](../diagrams/phi-4.svg)

## 適合與限制

- **優點**　在單層、相同頭寬下，較大的主幹仍可有較小的 KV 寬度。
- **限制**　多了深度和更大的前饋層，整體權重與解碼 FLOPs 仍比 Mini 高。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 40 |
| 主線寬度 | 5,120 |
| Q 頭 | 40 |
| KV 頭 | 10 |
| 每頭寬度 | 128 |
| 中間維度 | 17,920 |
| 詞表列數 | 100,352 |
| 位置欄位 | 16,384 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,621,440 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/phi-4.py
```

[入口及斷言](../examples/phi-4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [microsoft/phi-4 / config.json](https://huggingface.co/microsoft/phi-4/blob/main/config.json)
