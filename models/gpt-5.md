[← 全部模型](../README.md)　·　[上一篇](o4-mini.md)　·　[下一篇](gpt-51.md)　·　[研究比較](../docs/survey.md)

# GPT-5 · ChatGPT system

088　/　2025　/　OpenAI　/　**公開介面／訓練流程**

發布時的 ChatGPT 系統按難度與工具需求在快速模型及深入推理模型之間分流。產品分流與單層 MoE 分屬不同層次。

## 官方論文與程式

- **系統卡**　[GPT-5 System Card](https://openai.com/index/gpt-5-system-card/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-5.py)

[![GPT-5 · ChatGPT system · Fast / thinking router](../diagrams/gpt-5.svg)](../diagrams/gpt-5.svg)

## 適合與限制

- **優點**　簡單回覆與難題可以採不同延遲預算。
- **限制**　只看系統平均分會掩蓋錯誤分流造成的失敗，須按題目難度拆開。

## 公開行為與證據

Request + intent

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用明訂的難度門檻驗證路由決策。這是範例用戶端規則，未嘗試模擬內部路由器。

```bash
python examples/gpt-5.py
```

[入口及斷言](../examples/gpt-5.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing gpt 5](https://openai.com/index/introducing-gpt-5/)
