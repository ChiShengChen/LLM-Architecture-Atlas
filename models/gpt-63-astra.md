[← 全部模型](../README.md)　·　[上一篇](gpt-62-sol.md)　·　[下一篇](claude-46.md)　·　[研究比較](../docs/survey.md)　·　[多模態架構與實驗](../multimodal/models/astra.md)

# GPT-6.3 Astra

133　/　2026　/　OpenAI　/　**公開介面／訓練流程**

API 可接收文字、影像和音訊，輸出文字。固定推理強度與持續推理模式須擇一，影片理解另外透過工具。

## 官方論文與程式

- **系統卡**　[GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-63-astra.py)

[![GPT-6.3 Astra · Persistent reasoning option](../diagrams/gpt-63-astra.svg)](../diagrams/gpt-63-astra.svg)

## 適合與限制

- **優點**　多輪工具工作可以延續推理狀態，適合需要修正和重驗的長專案。
- **限制**　最大輸入 922,000、最大輸出 128,000，仍須預留後續資訊。持續模式還要管理中止與成本。

## 公開行為與證據

Text / image / audio

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,050,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

從不同修訂版恢復最近一次已驗證的數值，刻意加入較新但未驗證的紀錄。

```bash
python examples/gpt-63-astra.py
```

[入口及斷言](../examples/gpt-63-astra.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gpt-6.3-astra` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [openai.com · introducing gpt 6 3 astra](https://openai.com/index/introducing-gpt-6-3-astra/)
2. [developers.openai.com · gpt 6.3 astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
3. [developers.openai.com · text](https://developers.openai.com/api/docs/guides/text)
