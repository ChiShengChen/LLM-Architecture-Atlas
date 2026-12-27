[← 全部模型](../README.md)　·　[上一篇](gpt-61-sol.md)　·　[下一篇](gpt-62.md)　·　[研究比較](../docs/survey.md)

# GPT-6.1 Terra

130　/　2026　/　OpenAI　/　**公開介面／訓練流程**

以視覺定位與快速操作為觀察面。將介面上目標框正確率和下一步是否成功分開量。

## 官方論文與程式

- **系統卡**　[Addendum to GPT-6 Astra System Card: GPT-6.1 Terra](https://deploymentsafety.openai.com/gpt-6-1-terra)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-61-terra.py)

[![GPT-6.1 Terra · Visual interaction](../diagrams/gpt-61-terra.svg)](../diagrams/gpt-61-terra.svg)

## 適合與限制

- **優點**　高頻的畫面檢查可以採較快回應層級，便於收集重複試驗。
- **限制**　目標可見不代表可點，遮罩和失效控制項仍需以實際回饋辨認。

## 公開行為與證據

Screen + target

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

把邏輯座標換成裝置座標後核對中心點，不會操作真實設備。

```bash
python examples/gpt-61-terra.py
```

[入口及斷言](../examples/gpt-61-terra.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

另有選用的 `gpt-6.1-terra` [單次連線範例](../docs/method.md#live)。離線執行只列出請求內容，不讀取金鑰。

## 其他查核來源

1. [openai.com · introducing gpt 6 1 terra](https://openai.com/index/introducing-gpt-6-1-terra/)
2. [developers.openai.com · models](https://developers.openai.com/api/docs/models)
3. [developers.openai.com · text](https://developers.openai.com/api/docs/guides/text)
