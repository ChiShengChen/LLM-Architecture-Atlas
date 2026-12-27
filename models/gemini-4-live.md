[← 全部模型](../README.md)　·　[上一篇](gemini-4-neon.md)　·　[下一篇](grok-47.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/geminilive.md)

# Gemini 4 Live

147　/　2026　/　Google　/　**公開介面／訓練流程**

即時介面以串流接收語音和畫面。必須分開觀察首次發聲、完整句子及打斷後恢復。

## 官方論文與程式

- **模型卡**　[Gemini 4 Audio · Live & Live Translate](https://deepmind.google/models/model-cards/gemini-4-audio)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-4-live.py)

[![Gemini 4 Live · Real-time interaction](../diagrams/gemini-4-live.svg)](../diagrams/gemini-4-live.svg)

## 適合與限制

- **優點**　可在收到完整錄音之前回應，適合研究對話延遲。
- **限制**　分段和網路緩衝同樣影響延遲，離線檔案測不到真實互動品質。

## 公開行為與證據

Live audio + video

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用打亂的事件及時間戳測試首個抵達值。離線測試只涵蓋順序，沒有建立音訊串流。

```bash
python examples/gemini-4-live.py
```

[入口及斷言](../examples/gemini-4-live.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [blog.google · gemini 4 live gemini 4 live translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)
2. [ai.google.dev · models](https://ai.google.dev/gemini-api/docs/models)
