[← 全部模型](../README.md)　·　[上一篇](claude-48.md)　·　[下一篇](claude-fable-5.md)　·　[研究比較](../docs/survey.md)

# Gemini 3.5 Flash

138　/　2026　/　Google　/　**公開介面／訓練流程**

對長任務取樣每個工具請求，包括參數、回應與停止判斷。

## 官方論文與程式

- **模型卡**　[Gemini 3.5 Flash · Model Card](https://deepmind.google/models/model-cards/gemini-3-5-flash/)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-35.py)

[![Gemini 3.5 Flash · Action-oriented workflows](../diagrams/gemini-35.svg)](../diagrams/gemini-35.svg)

## 適合與限制

- **優點**　可按每一成功步驟的耗時評估高頻工具任務。
- **限制**　只追求第一個回應速度容易漏算無效動作，應記錄到達目標的總時間。

## 公開行為與證據

Task + actions

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/gemini-35.py
```

[入口及斷言](../examples/gemini-35.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [blog.google · gemini 3 5](https://blog.google/intl/zh-tw/products/explore-get-answers/gemini-3-5/)
