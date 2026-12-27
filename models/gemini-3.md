[← 全部模型](../README.md)　·　[上一篇](claude-45.md)　·　[下一篇](kimi-k25.md)　·　[研究比較](../docs/survey.md)

# Gemini 3 Pro

097　/　2025　/　Google　/　**公開介面／訓練流程**

以圖像與文字交叉檢索為代表，使用原始 Pro 發表時間，不把後續 Flash 規格併入。

[![Gemini 3 Pro · Cross-modal reasoning](../diagrams/gemini-3.svg)](../diagrams/gemini-3.svg)

## 適合與限制

- **優點**　可組成需要同時辨識圖形關係與文字限制的測試。
- **限制**　多模態分數難定位單一瓶頸，應另做只看文字和只看圖片的對照。

## 公開行為與證據

Media + instructions

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/gemini-3.py
```

[入口及斷言](../examples/gemini-3.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [blog.google · gemini 3](https://blog.google/products/gemini/gemini-3/)
