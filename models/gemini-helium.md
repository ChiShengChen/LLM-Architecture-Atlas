[← 全部模型](../README.md)　·　[上一篇](claude-sonnet-56.md)　·　[下一篇](claude-haiku-55.md)　·　[研究比較](../docs/survey.md)

# Gemini Helium

151　/　2026　/　Google　/　**公開介面／訓練流程**

此版針對大量文件及可分工的請求。資料依來源分組後，分別產出有格式的紀錄。

## 官方論文與程式

- **模型卡**　[Gemini Helium · Model Card](https://deepmind.google/models/model-cards/gemini-helium/)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-helium.py)

[![Gemini Helium · High-volume inference](../diagrams/gemini-helium.svg)](../diagrams/gemini-helium.svg)

## 適合與限制

- **優點**　可在大量獨立樣本上併發處理，觀察吞吐與錯誤數的關係。
- **限制**　並行樣本彼此看不到對方證據，後續仍要去除重複與處理矛盾。

## 公開行為與證據

Multimodal records

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/gemini-helium.py
```

[入口及斷言](../examples/gemini-helium.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gemini-helium` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [blog.google · introducing gemini helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
2. [ai.google.dev · models](https://ai.google.dev/gemini-api/docs/models)
3. [ai.google.dev · text generation](https://ai.google.dev/gemini-api/docs/text-generation)
