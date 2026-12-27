[← 全部模型](../README.md)　·　[上一篇](claude-opus-56.md)　·　[下一篇](gemini-helium.md)　·　[研究比較](../docs/survey.md)

# Claude Sonnet 5.6

150　/　2026　/　Anthropic　/　**公開介面／訓練流程**

同日發表的 Sonnet 著重高頻工作。對相同格式的文件做批次抽取，檢查欄位與缺失值。

## 官方論文與程式

- **系統卡**　[Claude Opus 5.6 and Sonnet 5.6 System Card](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-sonnet-56.py)

[![Claude Sonnet 5.6 · High-volume analysis](../diagrams/claude-sonnet-56.svg)](../diagrams/claude-sonnet-56.svg)

## 適合與限制

- **優點**　適合把單筆驗證擴至大量文件，統計失敗類型。
- **限制**　大量資料中的少數系統性誤讀會反覆出現，應按模板及欄位分組抽查。

## 公開行為與證據

Text + image

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/claude-sonnet-56.py
```

[入口及斷言](../examples/claude-sonnet-56.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `claude-sonnet-5-6` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [anthropic.com · claude opus 5 6 and sonnet 5 6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
2. [platform.claude.com · overview](https://platform.claude.com/docs/en/about-claude/models/overview)
3. [platform.claude.com · create](https://platform.claude.com/docs/en/api/messages/create)
4. [platform.claude.com · migration 2026 10 21](https://platform.claude.com/docs/en/api/migration-2026-10-21)
