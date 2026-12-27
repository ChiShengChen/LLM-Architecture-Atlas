[← 全部模型](../README.md)　·　[上一篇](gpt-6-luna.md)　·　[下一篇](gpt-61-terra.md)　·　[研究比較](../docs/survey.md)

# GPT-6.1 Sol

129　/　2026　/　OpenAI　/　**公開介面／訓練流程**

原廠把重複前綴與效率列為主要使用情境。快取命中是服務層統計，不直接等於模型 KV 結構。

## 官方論文與程式

- **系統卡**　[Addendum to GPT-6 Astra System Card: GPT-6.1 Sol](https://deploymentsafety.openai.com/gpt-6-1-sol)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-61-sol.py)

[![GPT-6.1 Sol · Cached context](../diagrams/gpt-61-sol.svg)](../diagrams/gpt-61-sol.svg)

## 適合與限制

- **優點**　同樣的程式庫可配多個問題重用，支援評估重複輸入帶來的節省。
- **限制**　前綴中的時間戳或欄位順序變動都可能降低重用效益，必須記錄實際命中。

## 公開行為與證據

Reusable project files

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。

```bash
python examples/gpt-61-sol.py
```

[入口及斷言](../examples/gpt-61-sol.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing gpt 6 1 sol](https://openai.com/index/introducing-gpt-6-1-sol/)
