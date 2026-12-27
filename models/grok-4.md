[← 全部模型](../README.md)　·　[上一篇](claude-4.md)　·　[下一篇](claude-45.md)　·　[研究比較](../docs/survey.md)

# Grok 4

095　/　2025　/　xAI　/　**公開介面／訓練流程**

將搜尋結果和程式計算納入回答工作流。保留工具是否啟用、查詢時間和證據版本。

[![Grok 4 · Search and computation](../diagrams/grok-4.svg)](../diagrams/grok-4.svg)

## 適合與限制

- **優點**　可以交叉比對即時資料與算術，便於追查數據來源。
- **限制**　來源在不同時間改變時，同一提示也可能得到不同答案。

## 公開行為與證據

Request + live sources

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用本地白名單計算面積，檢查把周長誤作面積的反例。沒有執行任意模型產生的程式碼。

```bash
python examples/grok-4.py
```

[入口及斷言](../examples/grok-4.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [x.ai · grok 4](https://x.ai/news/grok-4)
