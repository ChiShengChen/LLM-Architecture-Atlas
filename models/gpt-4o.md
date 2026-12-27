[← 全部模型](../README.md)　·　[上一篇](deepseek-v3.md)　·　[下一篇](o1.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/gpt4o.md)

# GPT-4o

053　/　2024　/　OpenAI　/　**公開介面／訓練流程**

原廠描述單一端到端模型處理多種模態，實際可用輸出依產品與端點而異。

## 官方論文與程式

- **系統卡**　[GPT-4o System Card](https://arxiv.org/abs/2410.21276)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-4o.py)

[![GPT-4o · Native multimodal model](../diagrams/gpt-4o.svg)](../diagrams/gpt-4o.svg)

## 適合與限制

- **優點**　保留語音時序與語氣線索，適合比較純逐字稿和包含聲音的輸入。
- **限制**　端到端輸出不易定位聽錯或理解錯，須用相同片段分別測聲音與文字。

## 公開行為與證據

Text / image / audio

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用打亂的事件及時間戳測試首個抵達值。離線測試只涵蓋順序，沒有建立音訊串流。

```bash
python examples/gpt-4o.py
```

[入口及斷言](../examples/gpt-4o.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · hello gpt 4o](https://openai.com/index/hello-gpt-4o/)
