[← 全部模型](../README.md)　·　[上一篇](gemini-25.md)　·　[下一篇](grok-4.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 4

094　/　2025　/　Anthropic　/　**公開介面／訓練流程**

以延伸思考期間交錯呼叫工具的流程為例。圖中外部執行器不屬於神經網路層。

## 官方論文與程式

- **系統卡**　[Claude 4 System Card](https://assets.claude.com/07b2a3f9902ee19fe39a36ca638e5ae987bc64dd.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-4.py)

[![Claude Opus 4 · Interleaved tool calls](../diagrams/claude-4.svg)](../diagrams/claude-4.svg)

## 適合與限制

- **優點**　模型能根據測試回饋重新決定下一步，適合多步開發。
- **限制**　每次外部查詢都可能延長關鍵路徑，需限制呼叫次數和設定超時。

## 公開行為與證據

Project + tools

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/claude-4.py
```

[入口及斷言](../examples/claude-4.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude 4](https://www.anthropic.com/news/claude-4)
