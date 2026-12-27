[← 全部模型](../README.md)　·　[上一篇](gpt-5.md)　·　[下一篇](gpt-52.md)　·　[研究比較](../docs/survey.md)

# GPT-5.1

089　/　2025　/　OpenAI　/　**公開介面／訓練流程**

發表版本包含 Instant 與 Thinking，並依問題調節思考時間。可用成對簡單與困難請求觀察差距。

## 官方論文與程式

- **系統卡**　[GPT-5.1 Instant and GPT-5.1 Thinking System Card Addendum](https://openai.com/index/gpt-5-system-card-addendum-gpt-5-1/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-51.py)

[![GPT-5.1 · Instant and Thinking](../diagrams/gpt-51.svg)](../diagrams/gpt-51.svg)

## 適合與限制

- **優點**　同系列可涵蓋短問答和需要仔細求解的工作。
- **限制**　自適應投入讓相同字數的請求也可能有不同延遲，平均字數不夠解釋成本。

## 公開行為與證據

Conversation + task

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用明訂的難度門檻驗證路由決策。這是範例用戶端規則，未嘗試模擬內部路由器。

```bash
python examples/gpt-51.py
```

[入口及斷言](../examples/gpt-51.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · gpt 5 1](https://openai.com/index/gpt-5-1/)
