[← 全部模型](../README.md)　·　[上一篇](o3-mini.md)　·　[下一篇](gpt-41.md)　·　[研究比較](../docs/survey.md)

# GPT-4.5

084　/　2025　/　OpenAI　/　**公開介面／訓練流程**

這次發表著重擴大非監督學習和自然對話，可以用保留事實的改寫測試語氣控制。

## 官方論文與程式

- **系統卡**　[GPT-4.5 system card](https://openai.com/index/gpt-4-5-system-card/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-45.py)

[![GPT-4.5 · Broad pretraining](../diagrams/gpt-45.svg)](../diagrams/gpt-45.svg)

## 適合與限制

- **優點**　適合以同一段素材測試不同讀者需要的解釋方式。
- **限制**　語句流暢不保證保留數字與限定詞，改寫結果需逐項核對。

## 公開行為與證據

Writing brief

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

檢查多輪中的後續更正是否取代過期數字。

```bash
python examples/gpt-45.py
```

[入口及斷言](../examples/gpt-45.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing gpt 4 5](https://openai.com/index/introducing-gpt-4-5/)
