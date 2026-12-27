[← 全部模型](../README.md)　·　[上一篇](llama-3.md)　·　[下一篇](deepseek-v2.md)　·　[研究比較](../docs/survey.md)

# Phi-3 Mini · 4K

042　/　2024　/　Microsoft　/　**原始設定或模型卡**

這張圖選擇 4K 版本，32 個頭各自保有 K 和 V。QKV 可以在同一個矩陣內投影。

## 官方論文與程式

- **論文／技術報告**　[Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone](https://arxiv.org/abs/2404.14219)
- **模型實作**　[Microsoft · modeling_phi3.py](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/blob/main/modeling_phi3.py)
- **原廠模型**　[microsoft/Phi-3-mini-4k-instruct](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/phi-3.py)

[![Phi-3 Mini · 4K · 3,072-wide local baseline](../diagrams/phi-3.svg)](../diagrams/phi-3.svg)

## 適合與限制

- **優點**　主幹比同代 7B 更窄，易於在普通硬體上研究小模型的參數和啟動量。
- **限制**　小參數量並不意味小快取，32 個 KV 頭比部分更大的 GQA 模型還多。

## 結構與證據

MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 3,072 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 96 |
| 中間維度 | 8,192 |
| 詞表列數 | 32,064 |
| 位置欄位 | 4,096 |
| 局部視窗 | 2,047 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 6,291,456 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/phi-3.py
```

[入口及斷言](../examples/phi-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [microsoft/Phi-3-mini-4k-instruct / config.json](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/blob/main/config.json)
