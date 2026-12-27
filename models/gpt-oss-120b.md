[← 全部模型](../README.md)　·　[上一篇](gpt-oss-20b.md)　·　[下一篇](deepseek-v31.md)　·　[研究比較](../docs/survey.md)

# gpt-oss · 120B

073　/　2025　/　OpenAI　/　**原始設定或模型卡**

和 20B 版一樣每層選四條分支，候選池從 32 擴至 128，堆疊從 24 擴至 36 層。

## 官方論文與程式

- **模型卡**　[gpt-oss-120b & gpt-oss-20b Model Card](https://arxiv.org/abs/2508.10925)
- **模型實作**　[OpenAI · PyTorch 參考實作](https://github.com/openai/gpt-oss/blob/main/gpt_oss/torch/model.py)
- **原廠模型**　[openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-oss-120b.py)

[![gpt-oss · 120B · 4 of 128 · window 128](../diagrams/gpt-oss-120b.svg)](../diagrams/gpt-oss-120b.svg)

## 適合與限制

- **優點**　可以固定每層選取數，直接觀察更大專家池的覆蓋率。
- **限制**　更多專家和更深主幹增加存放及派發負擔，不能用相同 top-k 推定相同延遲。

## 結構與證據

Local / global GQA | YaRN + RoPE | Gated MLP

| 欄位 | 數值 |
|---|---:|
| 層數 | 36 |
| 主線寬度 | 2,880 |
| Q 頭 | 64 |
| KV 頭 | 8 |
| 每頭寬度 | 64 |
| 每專家中間維度 | 2,880 |
| 詞表列數 | 201,088 |
| 位置欄位 | 131,072 |
| 候選專家 | 128 |
| 每次選取 | 4 |
| 局部視窗 | 128 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

運行一個局部和一個全域層，為 softmax 加入吸收機率的額外槽。門控用近似函數，省略量化和 Harmony 編碼。 保留 top-4，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gpt-oss-120b.py
```

[入口及斷言](../examples/gpt-oss-120b.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [openai/gpt-oss-120b / config.json](https://huggingface.co/openai/gpt-oss-120b/blob/main/config.json)
2. [openai.com · introducing gpt oss](https://openai.com/index/introducing-gpt-oss/)
