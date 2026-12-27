[← 全部模型](../README.md)　·　[上一篇](gemini-2.md)　·　[下一篇](llada.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-R1

060　/　2025　/　DeepSeek　/　**原始設定或模型卡**

主模型延用 V3 級主幹，加入冷啟動、強化學習和資料再訓練。這張圖不適用於 Qwen 或 Llama 蒸餾版。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)
- **模型實作**　[DeepSeek-R1 · modeling_deepseek.py](https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/main/modeling_deepseek.py)
- **原廠模型**　[deepseek-ai/DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1)
- **基座論文**　[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)
- **官方專案**　[DeepSeek · R1 專案與評測說明](https://github.com/deepseek-ai/DeepSeek-R1)

首列為 R1 的推理訓練論文。V3 報告用於比對基座架構。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-r1.py)

[![DeepSeek-R1 · V3 base · reasoning RL](../diagrams/deepseek-r1.svg)](../diagrams/deepseek-r1.svg)

## 適合與限制

- **優點**　和 V3 主幹形狀對齊，可把後訓練策略獨立列入推理研究。
- **限制**　答案可能包含很長的推理過程，解碼時間受輸出長度支配，也仍要查驗最後答案。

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
| 位置鍵維度 | 64 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先把共同 KV 壓成六維，再展開內容鍵值並附加獨立位置分量。沒有做推論核心的矩陣吸收或預測頭訓練。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-r1.py
```

[入口及斷言](../examples/deepseek-r1.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-R1 / config.json](https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/main/config.json)
