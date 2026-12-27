[← 全部模型](../README.md)　·　[上一篇](gemini-15.md)　·　[下一篇](gemini-2.md)　·　[研究比較](../docs/survey.md)

# Grok-2 Beta

058　/　2024　/　xAI　/　**公開介面／訓練流程**

以問答和資訊歸納為觀察點，保留當時的 Beta 名稱，不沿用 Grok-1 的八專家圖。

[![Grok-2 Beta · Assistant response](../diagrams/grok-2.svg)](../diagrams/grok-2.svg)

## 適合與限制

- **優點**　可和初代基座比較部署後的指令完成度。
- **限制**　歷史排序混合不同版本的對話偏好，不能當成內部架構的消融實驗。

## 公開行為與證據

Question + evidence

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/grok-2.py
```

[入口及斷言](../examples/grok-2.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [x.ai · grok 2](https://x.ai/news/grok-2)
