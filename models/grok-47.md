[← 全部模型](../README.md)　·　[上一篇](gemini-4-live.md)　·　[下一篇](claude-opus-56.md)　·　[研究比較](../docs/survey.md)

# Grok 4.7

148　/　2026　/　xAI　/　**公開介面／訓練流程**

文件列出圖文輸入和文字輸出，測試可把圖片觀察、外部查詢、回答驗收拆開。

## 官方論文與程式

- **模型卡**　[Grok 4.7 · Model Card](https://spacexsi.com/safety/model-cards/grok-4-7)
- **Python SDK**　[xAI · xai-sdk-python](https://github.com/xai-org/xai-sdk-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/grok-47.py)

[![Grok 4.7 · Agent tools](../diagrams/grok-47.svg)](../diagrams/grok-47.svg)

## 適合與限制

- **優點**　可在單一介面結合螢幕線索和資料查詢，使用回傳值驗證答案。
- **限制**　搜尋工具和模型本身的貢獻容易混淆，需要固定可見證據。

## 公開行為與證據

Text + image

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 500,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/grok-47.py
```

[入口及斷言](../examples/grok-47.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `grok-4.7` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [docs.x.ai · grok 4.7](https://docs.x.ai/developers/models/grok-4.7)
2. [docs.x.ai · quickstart](https://docs.x.ai/developers/quickstart)
