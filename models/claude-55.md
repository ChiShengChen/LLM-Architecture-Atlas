[← 全部模型](../README.md)　·　[上一篇](gemini-38.md)　·　[下一篇](gemini-4-argon.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 5.5

142　/　2026　/　Anthropic　/　**公開介面／訓練流程**

以查找專案證據後修改文件為例，要求能從結論追溯到工具回傳內容。

## 官方論文與程式

- **系統卡**　[Claude Opus 5.5 System Card](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-55.py)

[![Claude Opus 5.5 · Research and coding](../diagrams/claude-55.svg)](../diagrams/claude-55.svg)

## 適合與限制

- **優點**　可在同一輪驗證文件是否符合程式目前的行為。
- **限制**　只給來源名稱仍可能錯引內容，需檢查實際證據與結論的對應。

## 公開行為與證據

Project + sources

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/claude-55.py
```

[入口及斷言](../examples/claude-55.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude opus 5 5](https://www.anthropic.com/claude-opus-5-5)
