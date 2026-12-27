[← 全部模型](../README.md)　·　[上一篇](grok-2.md)　·　[下一篇](deepseek-r1.md)　·　[研究比較](../docs/survey.md)

# Gemini 2.0 Flash

059　/　2024　/　Google　/　**公開介面／訓練流程**

在 Flash 的發布描述中，工具使用與多模態是兩個可觀察介面。工具參數由外部控制器檢查。

## 官方論文與程式

- **模型卡**　[Gemini 2.0 Flash · Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-2.py)

[![Gemini 2.0 Flash · Native tool use](../diagrams/gemini-2.svg)](../diagrams/gemini-2.svg)

## 適合與限制

- **優點**　模型能用外部新資料補足既有內容，適合依環境狀態逐步完成任務。
- **限制**　工具成功不表示任務正確，還要檢查呼叫順序及來源是否符合問題。

## 公開行為與證據

Media + tool definitions

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/gemini-2.py
```

[入口及斷言](../examples/gemini-2.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [blog.google · google gemini ai update december 2024](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/)
