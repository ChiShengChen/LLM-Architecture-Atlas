[← 全部模型](../README.md)　·　[上一篇](kimi-k2.md)　·　[下一篇](lfm-2.md)　·　[研究比較](../docs/survey.md)

# SmolLM3 · 3B

069　/　2025　/　Hugging Face　/　**原始設定或模型卡**

每四層有一層略過旋轉位置，其餘層照常注入角度。輸入和輸出矩陣共用權重。

## 官方論文與程式

- **技術文章**　[SmolLM3: smol, multilingual, long-context reasoner](https://huggingface.co/blog/smollm3)
- **訓練框架**　[Hugging Face · SmolLM](https://github.com/huggingface/smollm)
- **原廠模型**　[HuggingFaceTB/SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/smollm-3.py)

[![SmolLM3 · 3B · Every fourth layer skips RoPE](../diagrams/smollm-3.svg)](../diagrams/smollm-3.svg)

## 適合與限制

- **優點**　能用較小模型比較位置注入的頻率，輸入輸出綁定也省下詞表權重。
- **限制**　全域層省去旋轉不會省掉注意力配對，長序列仍要管理 KV。

## 結構與證據

GQA | RoPE + NoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 36 |
| 主線寬度 | 2,048 |
| Q 頭 | 16 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 中間維度 | 11,008 |
| 詞表列數 | 128,256 |
| 位置欄位 | 65,536 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

令第四個注意力層略過位置旋轉。Scout 的分塊限制以短滑窗近似。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/smollm-3.py
```

[入口及斷言](../examples/smollm-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [HuggingFaceTB/SmolLM3-3B / config.json](https://huggingface.co/HuggingFaceTB/SmolLM3-3B/blob/main/config.json)
