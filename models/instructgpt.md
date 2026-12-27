[← 全部模型](../README.md)　·　[上一篇](bloom.md)　·　[下一篇](gpt-35.md)　·　[研究比較](../docs/survey.md)

# InstructGPT

017　/　2022　/　OpenAI　/　**公開介面／訓練流程**

先收集人工示範，再用排序資料擬合獎勵，最後用 PPO 調整策略。部署時不必把評分器串在每次回答之後。

## 官方論文與程式

- **論文／技術報告**　[Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

論文描述偏好訓練。SDK 只涵蓋 API 用戶端，沒有原訓練程式。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/instructgpt.py)

[![InstructGPT · SFT / reward / PPO](../diagrams/instructgpt.svg)](../diagrams/instructgpt.svg)

## 適合與限制

- **優點**　人類的相對偏好能轉成可訓練訊號，補足只猜下一詞的限制。
- **限制**　評分器可能偏愛有說服力但不正確的答案，仍需外部真值。

## 公開行為與證據

Prompt + rankings

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用成對偏好損失更新單一分數差，檢查損失下降。未訓練語言模型或執行 PPO。

```bash
python examples/instructgpt.py
```

[入口及斷言](../examples/instructgpt.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
