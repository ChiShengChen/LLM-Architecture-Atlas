[← 全部模型](../README.md)　·　[上一篇](qwen-3-next.md)　·　[下一篇](minimax-m2.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/qwen3vl.md)

# Qwen3-VL · 8B Instruct

077　/　2025　/　Alibaba　/　**原始設定或模型卡**

不同深度的視覺特徵除了進入輸入序列，也會注入語言主幹早期層。圖中數字只描述文字部分。

## 官方論文與程式

- **論文／技術報告**　[Qwen3-VL Technical Report](https://arxiv.org/abs/2511.21631)
- **官方專案**　[QwenLM · Qwen3-VL](https://github.com/QwenLM/Qwen3-VL)
- **原廠模型**　[Qwen/Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-3-vl.py)

[![Qwen3-VL · 8B Instruct · DeepStack feature injection](../diagrams/qwen-3-vl.svg)](../diagrams/qwen-3-vl.svg)

## 適合與限制

- **優點**　多層對齊保留不同尺度的視覺特徵，適合把文件結構和內容一起分析。
- **限制**　需要同步多個視覺特徵及位置索引，只插入一個影像向量會漏掉關鍵路徑。

## 結構與證據

QK-norm GQA | interleaved MRoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 36 |
| 主線寬度 | 4,096 |
| Q 頭 | 32 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 中間維度 | 12,288 |
| 詞表列數 | 151,936 |
| 位置欄位 | 262,144 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 非文字輸入只用三個合成特徵，不含真實感知塔。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-3-vl.py
```

[入口及斷言](../examples/qwen-3-vl.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3-VL-8B-Instruct / config.json](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/blob/main/config.json)
