[← 全部模型](../README.md)　·　[上一篇](gpt-52.md)　·　[下一篇](grok-3.md)　·　[研究比較](../docs/survey.md)

# Claude 3.7 Sonnet

091　/　2025　/　Anthropic　/　**公開介面／訓練流程**

在同一模型提供一般和延伸思考選項，以額外計算預算作可控變因。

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

## 查核來源

1. [anthropic.com · claude 3 7 sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)
