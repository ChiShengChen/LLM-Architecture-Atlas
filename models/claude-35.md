[← 全部模型](../README.md)　·　[上一篇](claude-3.md)　·　[下一篇](gemini-15.md)　·　[研究比較](../docs/survey.md)

# Claude 3.5 Sonnet

056　/　2024　/　Anthropic　/　**公開介面／訓練流程**

以原始 3.5 Sonnet 發表版本為準，將產出的程式碼放在外部測試流程，Artifacts 屬介面功能。

## 官方論文與程式

- **模型卡**　[Claude 3.5 Sonnet Model Card Addendum](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-35.py)

[![Claude 3.5 Sonnet · Code and visual iteration](../diagrams/claude-35.svg)](../diagrams/claude-35.svg)

## 適合與限制

- **優點**　可以把設計需求反覆改寫為可檢查的實作，縮短原型測試週期。
- **限制**　界面展示和可部署品質仍有差距，必須檢查錯誤處理及相容性。

## 公開行為與證據

Design + code

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。

```bash
python examples/claude-35.py
```

[入口及斷言](../examples/claude-35.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude 3 5 sonnet](https://www.anthropic.com/news/claude-3-5-sonnet)
