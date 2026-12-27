[← 全部模型](../README.md)　·　[上一篇](lfm-2.md)　·　[下一篇](gpt-oss-20b.md)　·　[研究比較](../docs/survey.md)

# GLM-4.5

071　/　2025　/　Z.ai　/　**原始設定或模型卡**

前三層稠密，後續 160 選 8。注意力的 96 個頭各寬 128，投影總寬超過主幹。

## 官方論文與程式

- **論文／技術報告**　[GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models](https://arxiv.org/abs/2508.06471)
- **官方專案**　[Z.ai · GLM-4.5](https://github.com/zai-org/GLM-4.5)
- **原廠模型**　[zai-org/GLM-4.5](https://huggingface.co/zai-org/GLM-4.5)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/glm-45.py)

[![GLM-4.5 · 96 Q heads · 8 KV heads](../diagrams/glm-45.svg)](../diagrams/glm-45.svg)

## 適合與限制

- **優點**　能單獨擴大查詢表達空間，控制共享歷史所占的寬度。
- **限制**　依 5,120 除以 96 來實作頭寬會出錯，必須讓主線與注意力投影各自定義形狀。

## 結構與證據

GQA | RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 92 |
| 主線寬度 | 5,120 |
| Q 頭 | 96 |
| KV 頭 | 8 |
| 每頭寬度 | 128 |
| 每專家中間維度 | 1,536 |
| 詞表列數 | 151,552 |
| 位置欄位 | 131,072 |
| 候選專家 | 160 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

用小型旋轉注意力及門控 FFN 測試因果可見性。若為分組查詢，將 KV 頭展開供同組查詢讀取。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 2,097,152 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/glm-45.py
```

[入口及斷言](../examples/glm-45.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [zai-org/GLM-4.5 / config.json](https://huggingface.co/zai-org/GLM-4.5/blob/main/config.json)
