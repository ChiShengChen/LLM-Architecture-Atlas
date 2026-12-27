[← 全部模型](../README.md)　·　[上一篇](claude-2.md)　·　[下一篇](deepseek-moe.md)　·　[研究比較](../docs/survey.md)

# Gemini 1.0 Pro

035　/　2023　/　Google　/　**公開介面／訓練流程**

Gemini 初代技術報告描述跨模態預訓練。這裡以圖文問答為觀測面，實際模態支援依部署版本而定。

## 官方論文與程式

- **論文／技術報告**　[Gemini: A Family of Highly Capable Multimodal Models](https://arxiv.org/abs/2312.11805)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-1.py)

[![Gemini 1.0 Pro · Native multimodal family](../diagrams/gemini-1.svg)](../diagrams/gemini-1.svg)

## 適合與限制

- **優點**　可把一部分證據放在圖片、一部分放在問題中，測試整合能力。
- **限制**　同系列尺寸與服務版本不同，不能將 Ultra 評分直接移到 Pro。

## 公開行為與證據

Text + media

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/gemini-1.py
```

[入口及斷言](../examples/gemini-1.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
