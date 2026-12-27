[← 全部模型](../README.md)　·　[上一篇](gemini-1.md)　·　[下一篇](qwen-15.md)　·　[研究比較](../docs/survey.md)

# DeepSeekMoE · 16B

036　/　2024　/　DeepSeek　/　**原始設定或模型卡**

第一層保留稠密 FFN，其餘層從 64 個小專家中選 6 個，另有 2 個共享專家承擔通用變換。

## 官方論文與程式

- **論文／技術報告**　[DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066)
- **模型實作**　[DeepSeek · modeling_deepseek.py](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/blob/main/modeling_deepseek.py)
- **原廠模型**　[deepseek-ai/deepseek-moe-16b-base](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-moe.py)

[![DeepSeekMoE · 16B · Fine-grained experts](../diagrams/deepseek-moe.svg)](../diagrams/deepseek-moe.svg)

## 適合與限制

- **優點**　共享分支能處理反覆出現的模式，路由分支可細分專長。
- **限制**　每個 token 同時送向多個目標，通訊量及路由統計比單專家更複雜。

## 結構與證據

MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 28 |
| 主線寬度 | 2,048 |
| Q 頭 | 16 |
| KV 頭 | 16 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 1,408 |
| 詞表列數 | 102,400 |
| 位置欄位 | 4,096 |
| 候選專家 | 64 |
| 每次選取 | 6 |
| 共享專家 | 2 |
| 稠密前綴層數 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 4,194,304 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/deepseek-moe.py
```

[入口及斷言](../examples/deepseek-moe.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/deepseek-moe-16b-base / config.json](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/blob/main/config.json)
