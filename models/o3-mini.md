[← 全部模型](../README.md)　·　[上一篇](nemotron-3-nano.md)　·　[下一篇](gpt-45.md)　·　[研究比較](../docs/survey.md)

# OpenAI o3-mini

083　/　2025　/　OpenAI　/　**公開介面／訓練流程**

發表時提供不同推理強度。要固定題目與取樣次數，才能衡量強度和成功率。

## 官方論文與程式

- **系統卡**　[OpenAI o3-mini System Card](https://openai.com/index/o3-mini-system-card/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/o3-mini.py)

[![OpenAI o3-mini · Selectable effort](../diagrams/o3-mini.svg)](../diagrams/o3-mini.svg)

## 適合與限制

- **優點**　可比較小模型在低、中、高預算下對可驗算題的投入。
- **限制**　最初版本缺少視覺能力，無法直接當作看圖數學模型評估。

## 公開行為與證據

STEM question

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/o3-mini.py
```

[入口及斷言](../examples/o3-mini.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · openai o3 mini](https://openai.com/index/openai-o3-mini/)
