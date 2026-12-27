[← 全部模型](../README.md)　·　[上一篇](claude-37.md)　·　[下一篇](gemini-25.md)　·　[研究比較](../docs/survey.md)

# Grok 3 Beta

092　/　2025　/　xAI　/　**公開介面／訓練流程**

發布時提供針對較難題目的思考選項。搜尋與求解應視為不同實驗條件。

[![Grok 3 Beta · Reasoning modes](../diagrams/grok-3.svg)](../diagrams/grok-3.svg)

## 適合與限制

- **優點**　可對同一數學問題建立固定答案，對比一般模式和額外推理。
- **限制**　一旦搜尋提供外部答案，結果就混入檢索效應，不能單獨代表推理。

## 公開行為與證據

Quantitative task

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/grok-3.py
```

[入口及斷言](../examples/grok-3.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [x.ai · grok 3](https://x.ai/news/grok-3)
