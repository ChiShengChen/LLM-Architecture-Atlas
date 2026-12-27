[← 全部模型](../README.md)　·　[上一篇](claude-fable-5.md)　·　[下一篇](gemini-38.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 5

140　/　2026　/　Anthropic　/　**公開介面／訓練流程**

以長任務中進度延續為例，在外部保留待辦事項、已驗證結果與來源。

[![Claude Opus 5 · Long-running tasks](../diagrams/claude-5.svg)](../diagrams/claude-5.svg)

## 適合與限制

- **優點**　可檢查跨回合時模型能否延續原始要求而不重做已完成的工作。
- **限制**　筆記若含過期結論會干擾新任務，需加入新舊版本衝突的測試。

## 公開行為與證據

Long project

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

從不同修訂版恢復最近一次已驗證的數值，刻意加入較新但未驗證的紀錄。

```bash
python examples/claude-5.py
```

[入口及斷言](../examples/claude-5.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [anthropic.com · claude opus 5](https://www.anthropic.com/news/claude-opus-5)
