[← 全部模型](../README.md)　·　[上一篇](gpt-62.md)　·　[下一篇](gpt-63-astra.md)　·　[研究比較](../docs/survey.md)

# GPT-6.2 Sol

132　/　2026　/　OpenAI　/　**公開介面／訓練流程**

此 API 版本接受圖文。總視窗、最大輸入與最大輸出分別為 1,050,000、922,000 及 128,000 個 token。

## 官方論文與程式

- **系統卡**　[GPT-6.2 System Card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-62-sol.py)

[![GPT-6.2 Sol · Coordinated tool use](../diagrams/gpt-62-sol.svg)](../diagrams/gpt-62-sol.svg)

## 適合與限制

- **優點**　可在長資料和多輪工具返回之間保留充足空間，支援跨步驟核對。
- **限制**　總視窗不可全當純輸入預算，錯估後可能在工具輸出回填時超限。

## 公開行為與證據

Text / images + tools

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,050,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/gpt-62-sol.py
```

[入口及斷言](../examples/gpt-62-sol.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gpt-6.2-sol` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [openai.com · introducing gpt 6 2 astra sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
2. [developers.openai.com · gpt 6.2 sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
3. [developers.openai.com · text](https://developers.openai.com/api/docs/guides/text)
