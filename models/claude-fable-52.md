[← 全部模型](../README.md)　·　[上一篇](gemini-4-argon.md)　·　[下一篇](gemini-4-carbon.md)　·　[研究比較](../docs/survey.md)

# Claude Fable 5.2

144　/　2026　/　Anthropic　/　**公開介面／訓練流程**

官方 API 目錄將此版定位於高難度推理與長程任務，支援圖文輸入及工具。

[![Claude Fable 5.2 · High-effort reasoning](../diagrams/claude-fable-52.svg)](../diagrams/claude-fable-52.svg)

## 適合與限制

- **優點**　可在相同驗收條件下對照高投入與一般任務模型的複雜題表現。
- **限制**　較高預設投入可能讓單純問題多花時間，需用分層題庫看邊際收益。

## 公開行為與證據

Research constraints

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/claude-fable-52.py
```

[入口及斷言](../examples/claude-fable-52.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `claude-fable-5-2` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 查核來源

1. [anthropic.com · fable](https://www.anthropic.com/claude/fable)
2. [platform.claude.com · overview](https://platform.claude.com/docs/en/about-claude/models/overview)
3. [platform.claude.com · create](https://platform.claude.com/docs/en/api/messages/create)
4. [platform.claude.com · migration 2026 10 21](https://platform.claude.com/docs/en/api/migration-2026-10-21)
