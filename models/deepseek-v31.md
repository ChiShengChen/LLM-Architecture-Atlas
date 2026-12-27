[← 全部模型](../README.md)　·　[上一篇](gpt-oss-120b.md)　·　[下一篇](seed-oss.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V3.1

074　/　2025　/　DeepSeek　/　**原始設定或模型卡**

主幹仍可對到 61 層與 256 選 8。模型卡區分思考和非思考用法，模式切換在輸入模板表達。

## 官方論文與程式

- **模型卡**　[DeepSeek-V3.1](https://huggingface.co/deepseek-ai/DeepSeek-V3.1)
- **模型實作**　[DeepSeek · V3 inference/model.py](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py)
- **原廠模型**　[deepseek-ai/DeepSeek-V3.1](https://huggingface.co/deepseek-ai/DeepSeek-V3.1)
- **基座論文**　[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)

發布方明示與 V3 共用結構，並指向 V3 的推論程式。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-v31.py)

[![DeepSeek-V3.1 · Hybrid thinking modes](../diagrams/deepseek-v31.svg)](../diagrams/deepseek-v31.svg)

## 適合與限制

- **優點**　同一部署可對比不同回答預算，減少切換整組權重的需求。
- **限制**　若只比較最後答案，容易漏掉長推理消耗的額外解碼時間。

## 結構與證據

MLA | decoupled RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 61 |
| 主線寬度 | 7,168 |
| Q 頭 | 128 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 129,280 |
| 位置欄位 | 163,840 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |
| KV 潛在維度 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-v31.py
```

[入口及斷言](../examples/deepseek-v31.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-V3.1 / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/blob/main/config.json)
