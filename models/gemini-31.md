[← 全部模型](../README.md)　·　[上一篇](claude-46.md)　·　[下一篇](claude-47.md)　·　[研究比較](../docs/survey.md)

# Gemini 3.1 Pro

135　/　2026　/　Google　/　**公開介面／訓練流程**

透過給定示例推斷新規則，觀察輸入順序、難度與求解成功率的關係。

## 官方論文與程式

- **模型卡**　[Gemini 3.1 Pro · Model Card](https://deepmind.google/models/model-cards/gemini-3-1-pro/)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-31.py)

[![Gemini 3.1 Pro · Complex reasoning](../diagrams/gemini-31.svg)](../diagrams/gemini-31.svg)

## 適合與限制

- **優點**　可用機器檢查的規則題測試抽象推理，降低文字評審偏差。
- **限制**　多種規則可能同時符合少數示例，評測須加入能排除替代規則的反例。

## 公開行為與證據

Pattern + examples

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/gemini-31.py
```

[入口及斷言](../examples/gemini-31.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [blog.google · gemini 3 1 pro](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/)
