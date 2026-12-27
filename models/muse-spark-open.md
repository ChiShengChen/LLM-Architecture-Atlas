[← 全部模型](../README.md)　·　[上一篇](kimi-k3.md)　·　[下一篇](glm-54.md)　·　[研究比較](../docs/survey.md)

# Muse Spark Open · 816B

111　/　2026　/　Meta　/　**原始設定或模型卡**

感知編碼器處理非文字輸入，語言主幹有查詢鍵正規化、注意力輸出門和可學殘差門，256 選 8。

## 官方論文與程式

- **模型卡**　[Muse Spark Open · 816B-A42B](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)
- **使用範例**　[Meta · Muse Spark Open Quickstart](https://github.com/meta-models/meta-oss-cookbook/blob/main/muse-spark/quickstart/README.md)
- **原廠模型**　[meta-models/Muse-Spark-Open-816B-A42B](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/muse-spark-open.py)

[![Muse Spark Open · 816B · 128 Q heads · 16 KV heads](../diagrams/muse-spark-open.svg)](../diagrams/muse-spark-open.svg)

## 適合與限制

- **優點**　讓視聽與文字在同一上下文中合併，門控可調整不同層回寫的比例。
- **限制**　1M 是各輸入共享的總預算，視訊與音訊會排擠文字可用空間。

## 結構與證據

Gated GQA | multimodal | Expert MLP

| 欄位 | 數值 |
|---|---:|
| 層數 | 62 |
| 主線寬度 | 8,192 |
| Q 頭 | 128 |
| KV 頭 | 16 |
| 每頭寬度 | 64 |
| 詞表列數 | 202,048 |
| 公告上下文或輸入量級 | 1,048,576 |
| 候選專家 | 256 |
| 每次選取 | 8 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

正規化查詢與鍵，在分支輸出加可學門。感知輸入為合成投影，沒有重建多模態編碼器。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/muse-spark-open.py
```

[入口及斷言](../examples/muse-spark-open.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [huggingface.co · muse_spark](https://huggingface.co/docs/transformers/main/model_doc/muse_spark)
