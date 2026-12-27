[← 全部模型](../README.md)　·　[上一篇](t5.md)　·　[下一篇](gpt-3.md)　·　[研究比較](../docs/survey.md)

# BART Large

009　/　2019　/　Meta　/　**原始設定或模型卡**

雙向閱讀被刪改或重排的文字，再由左至右重建。編碼器與解碼器各 12 層，採用絕對位置。

## 官方論文與程式

- **論文／技術報告**　[BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension](https://arxiv.org/abs/1910.13461)
- **官方專案**　[Meta · fairseq / BART](https://github.com/facebookresearch/fairseq/blob/main/examples/bart/README.md)
- **原廠模型**　[facebook/bart-large](https://huggingface.co/facebook/bart-large)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/bart.py)

[![BART Large · Denoising encoder + decoder](../diagrams/bart.svg)](../diagrams/bart.svg)

## 適合與限制

- **優點**　把句子重排或片段補全當作預訓練任務，便於轉到生成式摘要。
- **限制**　原始位置表會限制長文件的編碼長度，過長輸入須切段或改動位置機制。

## 結構與證據

MHA | learned | GELU

| 欄位 | 數值 |
|---|---:|
| 編碼與解碼各自層數 | 12 |
| 主線寬度 | 1,024 |
| Q 頭 | 16 |
| KV 頭 | 16 |
| 每頭寬度 | 64 |
| 中間維度 | 4,096 |
| 詞表列數 | 50,265 |
| 位置欄位 | 1,024 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

將來源倒序並固定解碼輸入，量測交叉注意力造成的輸出改變，同時測試解碼因果性。相對位置使用縮小的距離桶。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/bart.py
```

[入口及斷言](../examples/bart.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [facebook/bart-large / config.json](https://huggingface.co/facebook/bart-large/blob/main/config.json)
