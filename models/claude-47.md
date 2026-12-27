[← 全部模型](../README.md)　·　[上一篇](gemini-31.md)　·　[下一篇](claude-48.md)　·　[研究比較](../docs/survey.md)

# Claude Opus 4.7

136　/　2026　/　Anthropic　/　**公開介面／訓練流程**

發布著重細節視覺和大型程式任務。把同一目標呈現於高低解析度，檢查辨識與定位。

[![Claude Opus 4.7 · High-resolution vision](../diagrams/claude-47.svg)](../diagrams/claude-47.svg)

## 適合與限制

- **優點**　可分析密集介面及細小欄名，提高對版面細節的利用。
- **限制**　較清楚的輸入也可能消耗更多影像詞元，需把尺寸納入成本比較。

## 公開行為與證據

Detailed screenshots

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/claude-47.py
```

[入口及斷言](../examples/claude-47.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [anthropic.com · claude opus 4 7](https://www.anthropic.com/news/claude-opus-4-7)
