[← 全部模型](../README.md)　·　[上一篇](deepseek-v4-flash.md)　·　[下一篇](gpt-53.md)　·　[研究比較](../docs/survey.md)

# GPT-5.3 Codex

121　/　2026　/　OpenAI　/　**公開介面／訓練流程**

專門研究長時間程式修改，觀察模型提出修改、測試系統給回饋、再檢查的流程。

## 官方論文與程式

- **系統卡**　[GPT-5.3-Codex System Card](https://openai.com/index/gpt-5-3-codex-system-card/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-53-codex.py)

[![GPT-5.3 Codex · Agentic software work](../diagrams/gpt-53-codex.svg)](../diagrams/gpt-53-codex.svg)

## 適合與限制

- **優點**　能以可執行測試作為改動成敗依據，降低單靠語言自評的偏差。
- **限制**　測試覆蓋不足時，短期通過仍可能伴隨相容性回歸。

## 公開行為與證據

Files + tests

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。

```bash
python examples/gpt-53-codex.py
```

[入口及斷言](../examples/gpt-53-codex.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing gpt 5 3 codex](https://openai.com/index/introducing-gpt-5-3-codex/)
