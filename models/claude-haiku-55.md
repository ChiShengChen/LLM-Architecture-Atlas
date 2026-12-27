[← 全部模型](../README.md)　·　[上一篇](gemini-helium.md)　·　[下一篇](gpt-1.md)　·　[研究比較](../docs/survey.md)

# Claude Haiku 5.5

152　/　2026　/　Anthropic　/　**公開介面／訓練流程**

官方將 Haiku 定位於低延遲分類與路由工作。範例模擬先按風險和需求選擇處理路徑。

## 官方論文與程式

- **系統卡**　[Claude Haiku 5.5 System Card](https://www.anthropic.com/claude-haiku-5-5-system-card)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)
- **版本公告**　[Introducing Claude Haiku 5.5](https://www.anthropic.com/news/claude-haiku-5-5)

系統卡網址取自原廠索引。本次未能直接讀取文件，另附官方索引與發布頁。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-haiku-55.py)

[![Claude Haiku 5.5 · Classification and routing](../diagrams/claude-haiku-55.svg)](../diagrams/claude-haiku-55.svg)

## 適合與限制

- **優點**　大量容易判定的項目可快速分類，留出預算處理不確定案例。
- **限制**　一旦難題被錯分到一般路徑，後續就沒有較高投入的補救機會。

## 公開行為與證據

Incoming records

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用明訂的難度門檻驗證路由決策。這是範例用戶端規則，未嘗試模擬內部路由器。

```bash
python examples/claude-haiku-55.py
```

[入口及斷言](../examples/claude-haiku-55.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `claude-haiku-5-5` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [platform.claude.com · overview](https://platform.claude.com/docs/en/about-claude/models/overview)
2. [platform.claude.com · create](https://platform.claude.com/docs/en/api/messages/create)
3. [platform.claude.com · migration 2026 10 21](https://platform.claude.com/docs/en/api/migration-2026-10-21)
