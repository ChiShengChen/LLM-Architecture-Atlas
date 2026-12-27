[← 全部模型](../README.md)　·　[上一篇](gemini-4-carbon.md)　·　[下一篇](gemini-4-live.md)　·　[研究比較](../docs/survey.md)

# Gemini 4 Neon

146　/　2026　/　Google　/　**公開介面／訓練流程**

發表強調端到端完成時間與執行中調整指令。測試可在任務中途新增限制，檢查後續修改。

## 官方論文與程式

- **模型卡**　[Gemini 4 Neon · Model Card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- **Python SDK**　[Google · python-genai](https://github.com/googleapis/python-genai)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gemini-4-neon.py)

[![Gemini 4 Neon · Fast task completion](../diagrams/gemini-4-neon.svg)](../diagrams/gemini-4-neon.svg)

## 適合與限制

- **優點**　可以量測新限制加入後是否仍能保留原本正確的部分。
- **限制**　只計首個 token 時間無法反映返工，須算到測試全數通過。

## 公開行為與證據

Files + feedback

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。

```bash
python examples/gemini-4-neon.py
```

[入口及斷言](../examples/gemini-4-neon.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gemini-4-neon` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [blog.google · introducing gemini 4 neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
2. [ai.google.dev · models](https://ai.google.dev/gemini-api/docs/models)
3. [ai.google.dev · text generation](https://ai.google.dev/gemini-api/docs/text-generation)
