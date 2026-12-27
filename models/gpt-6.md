[← 全部模型](../README.md)　·　[上一篇](gpt-56.md)　·　[下一篇](gpt-6-sol.md)　·　[研究比較](../docs/survey.md)

# GPT-6 Astra

126　/　2026　/　OpenAI　/　**公開介面／訓練流程**

發布時以長專案和工具協作為重點。Codex 的跨視窗筆記屬工作環境行為，不能反推模型具備永久內部狀態。

## 官方論文與程式

- **系統卡**　[GPT-6 Astra System Card](https://deploymentsafety.openai.com/gpt-6-astra)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-6.py)

[![GPT-6 Astra · Cross-window work](../diagrams/gpt-6.svg)](../diagrams/gpt-6.svg)

## 適合與限制

- **優點**　可在長工作中留下已驗證的中間結果供後續步驟取用。
- **限制**　外部筆記若漏記例外，跨視窗後仍會失去資訊，需連回原始記錄。

## 公開行為與證據

Project + session notes

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

從不同修訂版恢復最近一次已驗證的數值，刻意加入較新但未驗證的紀錄。

```bash
python examples/gpt-6.py
```

[入口及斷言](../examples/gpt-6.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · gpt 6 astra](https://openai.com/index/gpt-6-astra/)
