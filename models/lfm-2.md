[← 全部模型](../README.md)　·　[上一篇](smollm-3.md)　·　[下一篇](glm-45.md)　·　[研究比較](../docs/survey.md)

# LFM2 · 1.2B

070　/　2025　/　Liquid AI　/　**原始設定或模型卡**

十層使用短程門控卷積，其餘六層使用分組注意力，混合次序依 full_attn_idxs 決定。

## 官方論文與程式

- **論文／技術報告**　[LFM2 Technical Report](https://arxiv.org/abs/2511.23404)
- **訓練框架**　[Liquid AI · liquid-finetune](https://github.com/Liquid4All/liquid-finetune)
- **原廠模型**　[LiquidAI/LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/lfm-2.py)

[![LFM2 · 1.2B · 10 short conv + 6 attention](../diagrams/lfm-2.svg)](../diagrams/lfm-2.svg)

## 適合與限制

- **優點**　大部分層只維持短卷積狀態，能在小裝置上壓低長歷史讀取。
- **限制**　卷積路徑無法單步讀取任意先前位置，遠距關聯依賴那六層注意力。

## 結構與證據

ShortConv / GQA | conv + RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 16 |
| 主線寬度 | 2,048 |
| 注意力分支 Q 頭 | 32 |
| 注意力分支 KV 頭 | 8 |
| 注意力分支 每頭寬度 | 64 |
| 詞表列數 | 65,536 |
| 位置欄位 | 128,000 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

串接兩個短程門控卷積與一個全域注意力，重現前段混合方式。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/lfm-2.py
```

[入口及斷言](../examples/lfm-2.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [LiquidAI/LFM2-1.2B / config.json](https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/config.json)
