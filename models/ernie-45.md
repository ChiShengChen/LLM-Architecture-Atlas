[← 全部模型](../README.md)　·　[上一篇](qwen-3-moe.md)　·　[下一篇](kimi-k2.md)　·　[研究比較](../docs/survey.md)

# ERNIE 4.5 · 21B-A3B

067　/　2025　/　Baidu　/　**原始設定或模型卡**

第 0 層為稠密前饋，後續 27 層設 64 選 6 和 2 個共享專家。這是文字預訓練版。

## 官方論文與程式

- **論文／技術報告**　[ERNIE 4.5 Technical Report](https://github.com/PaddlePaddle/ERNIE/blob/release/v1.5/docs/ERNIE_4_5_Technical_Report.pdf)
- **訓練框架**　[百度 · ERNIEKit](https://github.com/PaddlePaddle/ERNIE)
- **原廠模型**　[baidu/ERNIE-4.5-21B-A3B-PT](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-PT)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/ernie-45.py)

[![ERNIE 4.5 · 21B-A3B · 6 routed plus 2 shared](../diagrams/ernie-45.svg)](../diagrams/ernie-45.svg)

## 適合與限制

- **優點**　可和 DeepSeekMoE 的相同選取數進行對照，分離路由規則與注意力分組。
- **限制**　兩個共享專家的運算每步都要支付，不能把 6 除以 64 當作總啟用比例。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 28 |
| 主線寬度 | 2,560 |
| Q 頭 | 20 |
| KV 頭 | 4 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 1,536 |
| 詞表列數 | 103,424 |
| 位置欄位 | 131,072 |
| 候選專家 | 64 |
| 每次選取 | 6 |
| 共享專家 | 2 |
| 稠密前綴層數 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/ernie-45.py
```

[入口及斷言](../examples/ernie-45.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [baidu/ERNIE-4.5-21B-A3B-PT / config.json](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-PT/blob/main/config.json)
