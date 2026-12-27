[← 全部模型](../README.md)　·　[上一篇](gpt-6-sol.md)　·　[下一篇](gpt-61-sol.md)　·　[研究比較](../docs/survey.md)

# GPT-6 Luna

128　/　2026　/　OpenAI　/　**公開介面／訓練流程**

定位為大量、成本敏感的任務。測試以固定欄位、有效值和缺失值作為明確輸出契約。

## 官方論文與程式

- **系統卡**　[GPT-6 Sol and GPT-6 Luna · October 2026 update](https://deploymentsafety.openai.com/gpt-6-october)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)
- **系統卡附錄**　[GPT-6 Luna · 2026 年 10 月更新附錄](https://deploymentsafety.openai.com/gpt-6-luna-october-28-2026-addendum)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-6-luna.py)

[![GPT-6 Luna · High-volume work](../diagrams/gpt-6-luna.svg)](../diagrams/gpt-6-luna.svg)

## 適合與限制

- **優點**　適合重複分類或抽取，容易把無法驗證的輸出交回人工。
- **限制**　在稀有類別裡，整體準確率會遮住漏判，須分開看每類召回。

## 公開行為與證據

Short records

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/gpt-6-luna.py
```

[入口及斷言](../examples/gpt-6-luna.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gpt-6-luna` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [openai.com · introducing gpt 6 sol and luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/)
2. [developers.openai.com · models](https://developers.openai.com/api/docs/models)
3. [developers.openai.com · text](https://developers.openai.com/api/docs/guides/text)
