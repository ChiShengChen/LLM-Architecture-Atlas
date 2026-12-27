[← 全部模型](../README.md)　·　[上一篇](mistral.md)　·　[下一篇](yi.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/llava15.md)

# LLaVA 1.5 · 7B

026　/　2023　/　LLaVA　/　**原始設定或模型卡**

336 像素圖經 14 像素 patch 切成 24×24 個區塊，經視覺編碼器及 MLP 投影後送入文字主幹。

## 官方論文與程式

- **論文／技術報告**　[Improved Baselines with Visual Instruction Tuning](https://arxiv.org/abs/2310.03744)
- **官方專案**　[原作者 · LLaVA](https://github.com/haotian-liu/LLaVA)
- **原廠模型**　[liuhaotian/llava-v1.5-7b](https://huggingface.co/liuhaotian/llava-v1.5-7b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/llava-15.py)

[![LLaVA 1.5 · 7B · CLIP patches to Vicuna tokens](../diagrams/llava-15.svg)](../diagrams/llava-15.svg)

## 適合與限制

- **優點**　可重用已訓練的視覺塔與語言模型，直接研究投影器的對齊作用。
- **限制**　單張標準圖的 576 個 patch 會占用序列空間，細小文字也可能在縮圖時消失。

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
| 詞表列數 | 32,064 |
| 位置欄位 | 4,096 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 非文字輸入只用三個合成特徵，不含真實感知塔。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/llava-15.py
```

[入口及斷言](../examples/llava-15.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [llava-hf/llava-1.5-7b-hf / config.json](https://huggingface.co/llava-hf/llava-1.5-7b-hf/blob/main/config.json)
2. [lmsys/vicuna-7b-v1.5 / config.json](https://huggingface.co/lmsys/vicuna-7b-v1.5/blob/main/config.json)
