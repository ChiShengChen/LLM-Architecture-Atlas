[← 全部模型](../README.md)　·　[上一篇](gpt-4-turbo.md)　·　[下一篇](claude-2.md)　·　[研究比較](../docs/survey.md)

# Claude 1

033　/　2023　/　Anthropic　/　**公開介面／訓練流程**

最初公布的助理處理對話、問答和摘要。可觀察的是遵循任務要求的表現，沒有可核對的逐層模型表。

## 官方論文與程式

- **版本公告**　[Claude 1 · 發布說明](https://www.anthropic.com/news/introducing-claude)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude.py)

[![Claude 1 · Conversational assistant](../diagrams/claude.svg)](../diagrams/claude.svg)

## 適合與限制

- **優點**　適合測試多輪修正和語氣控制，對照早期單次補全介面。
- **限制**　封閉端點難以重現原始版本，歷史比較應保留原始輸入和回覆。

## 公開行為與證據

Dialogue + instructions

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

檢查多輪中的後續更正是否取代過期數字。

```bash
python examples/claude.py
```

[入口及斷言](../examples/claude.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
