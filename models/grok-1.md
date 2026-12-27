[← 全部模型](../README.md)　·　[上一篇](gemma.md)　·　[下一篇](jamba.md)　·　[研究比較](../docs/survey.md)

# Grok-1 · 314B

039　/　2024　/　xAI　/　**原廠資料＋轉換設定**

開放的是基礎預訓練權重。64 層各選兩個專家，並在注意力與 FFN 分支外做正規化。

## 官方論文與程式

- **版本公告**　[Open Release of Grok-1](https://x.ai/news/grok-os)
- **模型實作**　[xAI · model.py](https://github.com/xai-org/grok-1/blob/main/model.py)
- **原廠模型**　[xai-org/grok-1](https://huggingface.co/xai-org/grok-1)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/grok-1.py)

[![Grok-1 · 314B · 48 Q heads · 8 experts](../diagrams/grok-1.svg)](../diagrams/grok-1.svg)

## 適合與限制

- **優點**　能直接研究大規模稀疏基座在沒有對話後訓練時的行為。
- **限制**　314B 總權重仍很大，簡單的專家實作未必能取得稀疏計算的理論速度。

## 結構與證據

GQA | RoPE | Gated MLP

| 欄位 | 數值 |
|---|---:|
| 層數 | 64 |
| 主線寬度 | 6,144 |
| Q 頭 | 48 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 詞表列數 | 131,072 |
| 位置欄位 | 8,192 |
| 候選專家 | 8 |
| 每次選取 | 2 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

部分尺寸取自社群轉換設定。第一個來源列出轉換者，官方論文或模型卡另列。轉換環境的長度限制可能不同。

## Python 實驗

在分支入口與回到殘差前都做正規化。用短視窗觀察不同可見範圍，保留代表性局部和全域順序。 保留 top-2，候選專家池縮到 8 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。 專家門控為示意版本。

```bash
python examples/grok-1.py
```

[入口及斷言](../examples/grok-1.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [hpcai-tech/grok-1 / config.json](https://huggingface.co/hpcai-tech/grok-1/blob/main/config.json)
2. [github.com · grok 1](https://github.com/xai-org/grok-1)
