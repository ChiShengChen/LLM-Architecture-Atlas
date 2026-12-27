[← 全部模型](../README.md)　·　[上一篇](gpt-51.md)　·　[下一篇](claude-37.md)　·　[研究比較](../docs/survey.md)

# GPT-5.2

090　/　2025　/　OpenAI　/　**公開介面／訓練流程**

以試算表、長文與專業文件作為測試對象。交付物要另外驗算公式和欄位。

## 官方論文與程式

- **系統卡**　[Update to GPT-5 System Card: GPT-5.2](https://openai.com/index/gpt-5-system-card-update-gpt-5-2/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-52.py)

[![GPT-5.2 · Professional artifacts](../diagrams/gpt-52.svg)](../diagrams/gpt-52.svg)

## 適合與限制

- **優點**　可把跨表查找與報表整理合併成一個任務。
- **限制**　外觀完成的文件仍可能有隱藏的公式引用錯誤，需保留計算真值。

## 公開行為與證據

Table + instructions

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/gpt-52.py
```

[入口及斷言](../examples/gpt-52.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing gpt 5 2](https://openai.com/index/introducing-gpt-5-2/)
