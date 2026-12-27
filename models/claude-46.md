[← 全部模型](../README.md)　·　[上一篇](gpt-63-astra.md)　·　[下一篇](gemini-31.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 4.6

134　/　2026　/　Anthropic　/　**公開介面／訓練流程**

初次發布包含長上下文測試，應分開保留預覽功能和正式可用範圍的紀錄。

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

## 查核來源

1. [anthropic.com · claude opus 4 6](https://www.anthropic.com/news/claude-opus-4-6)
