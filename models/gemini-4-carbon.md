[← 全部模型](../README.md)　·　[上一篇](claude-fable-52.md)　·　[下一篇](gemini-4-neon.md)　·　[研究比較](../docs/survey.md)

# Gemini 4 Carbon

145　/　2026　/　Google　/　**公開介面／訓練流程**

介面接受文字、圖像、聲音、影片及文件。測試以來源檔案與逐欄答案的關係為主。

## 官方論文與程式

- **模型卡**　[Gemini 4 Carbon · Model Card](https://deepmind.google/models/model-cards/gemini-4-carbon/)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-4-carbon.py)

[![Gemini 4 Carbon · Multimodal reasoning](../diagrams/gemini-4-carbon.svg)](../diagrams/gemini-4-carbon.svg)

## 適合與限制

- **優點**　可省去多種格式間的手動轉錄，便於跨資料型態比對同一事實。
- **限制**　各模態共用上下文，輸入一段長影片會減少可供文件使用的額度。

## 公開行為與證據

Documents + media

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/gemini-4-carbon.py
```

[入口及斷言](../examples/gemini-4-carbon.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gemini-4-carbon` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [blog.google · introducing gemini 4 carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)
2. [ai.google.dev · models](https://ai.google.dev/gemini-api/docs/models)
3. [ai.google.dev · text generation](https://ai.google.dev/gemini-api/docs/text-generation)
