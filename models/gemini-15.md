[← 全部模型](../README.md)　·　[上一篇](claude-35.md)　·　[下一篇](grok-2.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/gemini15.md)

# Gemini 1.5 Pro

057　/　2024　/　Google　/　**公開介面／訓練流程**

原廠明確提到 MoE，但路由分支數與層別未充分公開。此頁採早期 1M 情境，後來研究亦測試更長序列。

## 官方論文與程式

- **論文／技術報告**　[Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context](https://arxiv.org/abs/2403.05530)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-15.py)

[![Gemini 1.5 Pro · MoE · public description](../diagrams/gemini-15.svg)](../diagrams/gemini-15.svg)

## 適合與限制

- **優點**　可對音訊、影片與文件做跨段定位，直接比較長距線索能否一起找回。
- **限制**　原廠提到 MoE 仍不足以計算啟用參數與快取，必須量測服務端行為。

## 公開行為與證據

Long multimodal input

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。

```bash
python examples/gemini-15.py
```

[入口及斷言](../examples/gemini-15.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [blog.google · google gemini next generation model february 2024](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)
