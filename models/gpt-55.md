[← 全部模型](../README.md)　·　[上一篇](gpt-54.md)　·　[下一篇](gpt-56.md)　·　[研究比較](../docs/survey.md)

# GPT-5.5

124　/　2026　/　OpenAI　/　**公開介面／訓練流程**

可交付需要多步工具的工作，重點是步驟之間如何依先前結果修正計畫。

## 官方論文與程式

- **系統卡**　[GPT-5.5 System Card](https://openai.com/index/gpt-5-5-system-card/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-55.py)

[![GPT-5.5 · Multi-step delegation](../diagrams/gpt-55.svg)](../diagrams/gpt-55.svg)

## 適合與限制

- **優點**　把查找與驗證連在一起，能處理事前無法寫死全部步驟的任務。
- **限制**　工具回傳若有錯，後續可能逐步放大偏差，應加入停損和結束條件。

## 公開行為與證據

Goal + resources

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/gpt-55.py
```

[入口及斷言](../examples/gpt-55.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing gpt 5 5](https://openai.com/index/introducing-gpt-5-5/)
