[← 全部模型](../README.md)　·　[上一篇](grok-4.md)　·　[下一篇](gemini-3.md)　·　[研究比較](../docs/survey.md)

# Claude Sonnet 4.5

096　/　2025　/　Anthropic　/　**公開介面／訓練流程**

針對延續多步的修改，檢查每輪編輯是否推進相同驗收條件。

## 官方論文與程式

- **系統卡**　[Claude Sonnet 4.5 System Card](https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-45.py)

[![Claude Sonnet 4.5 · Long coding sessions](../diagrams/claude-45.svg)](../diagrams/claude-45.svg)

## 適合與限制

- **優點**　可把分散於多個檔案的變更串聯起來，讓每輪都有測試結果。
- **限制**　工作越長越容易累積範圍外變動，需追蹤差異與未修改檔案。

## 公開行為與證據

Repository + issue

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。

```bash
python examples/claude-45.py
```

[入口及斷言](../examples/claude-45.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude sonnet 4 5](https://www.anthropic.com/news/claude-sonnet-4-5)
