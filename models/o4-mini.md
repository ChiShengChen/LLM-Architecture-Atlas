[← 全部模型](../README.md)　·　[上一篇](o3.md)　·　[下一篇](gpt-5.md)　·　[研究比較](../docs/survey.md)

# OpenAI o4-mini

087　/　2025　/　OpenAI　/　**公開介面／訓練流程**

小型推理模型可處理圖片，能把同一題拆成讀圖和算術兩個可核對步驟。

## 官方論文與程式

- **系統卡**　[OpenAI o3 and o4-mini System Card](https://openai.com/index/o3-o4-mini-system-card/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/o4-mini.py)

[![OpenAI o4-mini · Compact visual reasoning](../diagrams/o4-mini.svg)](../diagrams/o4-mini.svg)

## 適合與限制

- **優點**　適合反覆測試圖表定位或縮放條件對答案的影響。
- **限制**　圖例或座標一旦讀錯，後面算式正確仍會失分。

## 公開行為與證據

Chart + question

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/o4-mini.py
```

[入口及斷言](../examples/o4-mini.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [openai.com · introducing o3 and o4 mini](https://openai.com/index/introducing-o3-and-o4-mini/)
