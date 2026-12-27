[← 全部模型](../README.md)　·　[上一篇](deepseek-llm.md)　·　[下一篇](mamba.md)　·　[研究比較](../docs/survey.md)

# Mixtral · 8×7B

029　/　2023　/　Mistral AI　/　**原始設定或模型卡**

每個位置選兩個 FFN，把兩個輸出依路由分數加權，注意力和嵌入仍共用。

## 官方論文與程式

- **論文／技術報告**　[Mixtral of Experts](https://arxiv.org/abs/2401.04088)
- **模型實作**　[Mistral AI · mistral-inference](https://github.com/mistralai/mistral-inference)
- **原廠模型**　[mistralai/Mixtral-8x7B-v0.1](https://huggingface.co/mistralai/Mixtral-8x7B-v0.1)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mixtral.py)

[![Mixtral · 8×7B · 2 routed experts out of 8](../diagrams/mixtral.svg)](../diagrams/mixtral.svg)

## 適合與限制

- **優點**　可用少於完整八條分支的前饋運算，讓不同 token 選不同子網路。
- **限制**　未啟用的專家仍須儲存，跨裝置派發及不均勻負載可能抵銷計算收益。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 14,336 |
| 詞表列數 | 32,000 |
| 位置欄位 | 32,768 |
| 候選專家 | 8 |
| 每次選取 | 2 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 保留 top-2，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/mixtral.py
```

[入口及斷言](../examples/mixtral.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [mistralai/Mixtral-8x7B-v0.1 / config.json](https://huggingface.co/mistralai/Mixtral-8x7B-v0.1/blob/main/config.json)
