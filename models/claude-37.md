[← 全部模型](../README.md)　·　[上一篇](gpt-52.md)　·　[下一篇](grok-3.md)　·　[研究比較](../docs/survey.md)

# Claude 3.7 Sonnet

091　/　2025　/　Anthropic　/　**公開介面／訓練流程**

在同一模型提供一般和延伸思考選項，以額外計算預算作可控變因。

## 官方論文與程式

- **系統卡**　[Claude 3.7 Sonnet System Card](https://assets.claude.com/9ff93dfa8f445c932415d335c88852ef47f1201e.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-37.py)

[![Claude 3.7 Sonnet · Extended thinking](../diagrams/claude-37.svg)](../diagrams/claude-37.svg)

## 適合與限制

- **優點**　可用同一組任務測試延長推理在哪些題型真正有幫助。
- **限制**　分配的最高預算不等於實際消耗，報告要記錄回傳的使用量。

## 公開行為與證據

Task + budget

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/claude-37.py
```

[入口及斷言](../examples/claude-37.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude 3 7 sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)
