[← 全部模型](../README.md)　·　[上一篇](pythia.md)　·　[下一篇](rwkv-4.md)　·　[研究比較](../docs/survey.md)

# LLaMA · 7B

020　/　2023　/　Meta　/　**原始設定或模型卡**

每層做兩次 RMSNorm，旋轉查詢與鍵，再以 SiLU 門乘上另一支線性投影。

## 官方論文與程式

- **論文／技術報告**　[LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971)
- **模型實作**　[Meta · llama_v1 / model.py](https://github.com/meta-llama/llama/blob/llama_v1/llama/model.py)
- **原廠索引**　[Meta · README 末段的原版分支說明](https://github.com/meta-llama/llama)

連結指到最初版本的分支。主分支後來已改為 Llama 2。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llama.py)

[![LLaMA · 7B · RMSNorm plus gated FFN](../diagrams/llama.svg)](../diagrams/llama.svg)

## 適合與限制

- **優點**　提供後續許多架構共用的清楚基準，可單獨替換正規化、位置和門控。
- **限制**　原版 7B 仍為每個查詢頭保留一組 KV，2,048 位置不適合直接測超長文件。

## 結構與證據

MHA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 32 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 32 |
| 每頭寬度 | 128 |
| 中間維度 | 11,008 |
| 詞表列數 | 32,000 |
| 公告上下文或輸入量級 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llama.py
```

[入口及斷言](../examples/llama.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。
