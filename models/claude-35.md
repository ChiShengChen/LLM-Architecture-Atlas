[← 全部模型](../README.md)　·　[上一篇](claude-3.md)　·　[下一篇](gemini-15.md)　·　[研究比較](../docs/survey.md)

# Claude 3.5 Sonnet

056　/　2024　/　Anthropic　/　**公開介面／訓練流程**

以原始 3.5 Sonnet 發表版本為準，將產出的程式碼放在外部測試流程，Artifacts 屬介面功能。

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

## 查核來源

1. [anthropic.com · claude 3 5 sonnet](https://www.anthropic.com/news/claude-3-5-sonnet)
