[← 全部模型](../README.md)　·　[上一篇](llava-15.md)　·　[下一篇](deepseek-llm.md)　·　[研究比較](../docs/survey.md)

# Yi · 34B

027　/　2023　/　01.AI　/　**原始設定或模型卡**

56 個查詢分成 8 組，每組 7 頭。這裡選的是原始 4K 版本。

## 官方論文與程式

- **論文／技術報告**　[Yi: Open Foundation Models by 01.AI](https://arxiv.org/abs/2403.04652)
- **官方專案**　[01.AI · Yi](https://github.com/01-ai/Yi)
- **原廠模型**　[01-ai/Yi-34B](https://huggingface.co/01-ai/Yi-34B)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/yi.py)

[![Yi · 34B · 7 queries per KV group](../diagrams/yi.svg)](../diagrams/yi.svg)

## 適合與限制

- **優點**　用非二次方的組大小，可抓出 GQA 實作對分組數的隱含假設。
- **限制**　須確認張量平行切分同時容納 56 與 8 頭，不能把長文本衍生版的上限移植過來。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 60 |
| 主線寬度 | 7,168 |
| Q 頭 | 56 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 20,480 |
| 詞表列數 | 64,000 |
| 位置欄位 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/yi.py
```

[入口及斷言](../examples/yi.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [01-ai/Yi-34B / config.json](https://huggingface.co/01-ai/Yi-34B/blob/main/config.json)
