[← 全部模型](../README.md)　·　[上一篇](mamba-2.md)　·　[下一篇](gemma-2.md)　·　[研究比較](../docs/survey.md)

# Qwen2 · 7B

045　/　2024　/　Alibaba　/　**原始設定或模型卡**

28 個查詢只使用 4 個 KV 頭，和 Qwen1.5 的 32 組獨立鍵值形成對照。

## 官方論文與程式

- **論文／技術報告**　[Qwen2 Technical Report](https://arxiv.org/abs/2407.10671)
- **官方專案**　[QwenLM · Qwen 系列共用專案](https://github.com/QwenLM/Qwen3)
- **原廠模型**　[Qwen/Qwen2-7B](https://huggingface.co/Qwen/Qwen2-7B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-2.py)

[![Qwen2 · 7B · 7 queries per group](../diagrams/qwen-2.svg)](../diagrams/qwen-2.svg)

## 適合與限制

- **優點**　每個位置的 KV 投影數明顯減少，較容易在相同記憶體下增加批次。
- **限制**　與舊版同時改了寬度與層數，實測延遲差不能單獨歸因於 GQA。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 28 |
| 主線寬度 | 3,584 |
| Q 頭 | 28 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 中間維度 | 18,944 |
| 詞表列數 | 152,064 |
| 位置欄位 | 131,072 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-2.py
```

[入口及斷言](../examples/qwen-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen2-7B / config.json](https://huggingface.co/Qwen/Qwen2-7B/blob/main/config.json)
