[← 全部模型](../README.md)　·　[上一篇](gpt-63-astra.md)　·　[下一篇](gemini-31.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 4.6

134　/　2026　/　Anthropic　/　**公開介面／訓練流程**

初次發布包含長上下文測試，應分開保留預覽功能和正式可用範圍的紀錄。

## 官方論文與程式

- **系統卡**　[Claude Opus 4.6 System Card](https://assets.claude.com/0dd865075ad3132672ee0ab40b05a53f14cf5288.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-46.py)

[![Claude Opus 4.6 · Long-context agent](../diagrams/claude-46.svg)](../diagrams/claude-46.svg)

## 適合與限制

- **優點**　適合用跨模組缺陷測試是否找得到遠距依賴。
- **限制**　只量單點找回不足以說明能否整合多個互相制約的檔案。

## 公開行為與證據

Repository + documents

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。

```bash
python examples/claude-46.py
```

[入口及斷言](../examples/claude-46.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude opus 4 6](https://www.anthropic.com/news/claude-opus-4-6)
