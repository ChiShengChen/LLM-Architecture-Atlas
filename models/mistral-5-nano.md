[← 全部模型](../README.md)　·　[上一篇](minimax-m31.md)　·　[下一篇](mistral-5-flash.md)　·　[研究比較](../docs/survey.md)

# Mistral 5 Nano Preview

117　/　2026　/　Mistral AI　/　**原始設定或模型卡**

72 層主線寬 3,072，專家先投影到 768 維潛在空間。每個位置從 512 選 10 並加一個共享專家。

## 官方論文與程式

- **模型卡**　[Mistral 5 Nano Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **模型實作**　[Mistral · NemoChonk Preview 專用 vLLM 分支](https://github.com/mistral/Mistral5-NemoChonk-Preview)
- **原廠模型**　[mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mistral-5-nano.py)

[![Mistral 5 Nano Preview · 768-wide expert bottleneck](../diagrams/mistral-5-nano.svg)](../diagrams/mistral-5-nano.svg)

## 適合與限制

- **優點**　先壓低送進專家的寬度，再增加候選分支，能控制每次派發的輸入尺寸。
- **限制**　潛在投影形成資訊瓶頸，且單一 KV 頭仍要為所有查詢提供歷史表示。

## 結構與證據

DSA + MQA | NoPE | Latent expert

| 欄位 | 數值 |
|---|---:|
| 層數 | 72 |
| 主線寬度 | 3,072 |
| Q 頭 | 16 |
| KV 頭 | 1 |
| 每頭寬度 | 256 |
| 每專家中間維度 | 4,096 |
| 詞表列數 | 262,144 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 512 |
| 每次選取 | 10 |
| 共享專家 | 1 |
| 稠密前綴層數 | 0 |
| 索引預算 | 2,048 |
| 專家潛在維度 | 768 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

示範不注入旋轉位置、選擇歷史位置、經降維後分派專家。省略跨層索引快取、低精度核心與額外捷徑。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-10，候選專家池縮到 20 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 524,288 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/mistral-5-nano.py
```

[入口及斷言](../examples/mistral-5-nano.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [mistralai/NemoChonk-Nano-95B-A7B-Preview / params.json](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/params.json)
2. [docs.mistral.ai · 2026 12 17 mistral 5 nano and flash public preview](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview/)
