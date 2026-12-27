[← 全部模型](../README.md)　·　[上一篇](grok-47.md)　·　[下一篇](claude-sonnet-56.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 5.6

149　/　2026　/　Anthropic　/　**公開介面／訓練流程**

此版本著重密集圖表、視覺與空間理解。API 目錄列出圖文輸入、文字輸出與自適應思考。

[![Claude Opus 5.6 · Spatial reasoning](../diagrams/claude-opus-56.svg)](../diagrams/claude-opus-56.svg)

## 適合與限制

- **優點**　可將圖上的座標和數值逐項配對，測試密集文件閱讀。
- **限制**　相鄰標籤仍可能對錯，必須保留框選位置與欄位的對照。

## 公開行為與證據

Charts + documents

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/claude-opus-56.py
```

[入口及斷言](../examples/claude-opus-56.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `claude-opus-5-6` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 查核來源

1. [anthropic.com · claude opus 5 6 and sonnet 5 6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
2. [platform.claude.com · overview](https://platform.claude.com/docs/en/about-claude/models/overview)
3. [platform.claude.com · create](https://platform.claude.com/docs/en/api/messages/create)
4. [platform.claude.com · migration 2026 10 21](https://platform.claude.com/docs/en/api/migration-2026-10-21)
