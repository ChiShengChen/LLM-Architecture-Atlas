[← 全部模型](../README.md)　·　[上一篇](claude-47.md)　·　[下一篇](gemini-35.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 4.8

137　/　2026　/　Anthropic　/　**公開介面／訓練流程**

以改動前後行為一致性為測試重點，驗證同一問題能否跨步完成並回報限制。

## 官方論文與程式

- **系統卡**　[Claude Opus 4.8 System Card](https://assets.claude.com/0f0c97ad20d8005706296bd92aa1c27c6b2f4f61.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-48.py)

[![Claude Opus 4.8 · Agentic engineering](../diagrams/claude-48.svg)](../diagrams/claude-48.svg)

## 適合與限制

- **優點**　適合以測試失敗追蹤修復過程，保留程式可驗證性。
- **限制**　模型自行宣告完成可能忽略未測情境，需要獨立的隱藏測試。

## 公開行為與證據

Specification + tests

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。

```bash
python examples/claude-48.py
```

[入口及斷言](../examples/claude-48.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude opus 4 8](https://www.anthropic.com/news/claude-opus-4-8)
