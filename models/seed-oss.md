[← 全部模型](../README.md)　·　[上一篇](deepseek-v31.md)　·　[下一篇](qwen-3-next.md)　·　[研究比較](../docs/survey.md)

# Seed-OSS · 36B Base

075　/　2025　/　ByteDance　/　**原始設定或模型卡**

設定把 80 個查詢頭映射到 8 組 KV，位置欄位為 524,288。此處選用基座而非聊天版。

## 官方論文與程式

- **模型卡**　[Seed-OSS · 36B Base](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base)
- **官方專案**　[ByteDance Seed · seed-oss](https://github.com/ByteDance-Seed/seed-oss)
- **原廠模型**　[ByteDance-Seed/Seed-OSS-36B-Base](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/seed-oss.py)

[![Seed-OSS · 36B Base · 80 Q heads · 8 KV heads](../diagrams/seed-oss.svg)](../diagrams/seed-oss.svg)

## 適合與限制

- **優點**　在長上下文稠密模型中，能隔離快取頭數與權重路由的影響。
- **限制**　全域注意力的預填仍隨長度平方增加，位置表數字無法代表單卡可實際處理的長度。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 64 |
| 主線寬度 | 5,120 |
| Q 頭 | 80 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 27,648 |
| 詞表列數 | 155,136 |
| 位置欄位 | 524,288 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/seed-oss.py
```

[入口及斷言](../examples/seed-oss.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [ByteDance-Seed/Seed-OSS-36B-Base / config.json](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base/blob/main/config.json)
