[← 全部模型](../README.md)　·　[上一篇](o1.md)　·　[下一篇](claude-35.md)　·　[研究比較](../docs/survey.md)

# Claude 3 Opus

055　/　2024　/　Anthropic　/　**公開介面／訓練流程**

Claude 3 加入視覺理解，本頁以 Opus 讀文件和表格為例。

[![Claude 3 Opus · Visual document reading](../diagrams/claude-3.svg)](../diagrams/claude-3.svg)

## 適合與限制

- **優點**　可把掃描表格和說明文字一起解釋，減少預先轉錄需求。
- **限制**　小字、傾斜及相似欄位可能使行列對錯，應逐格核對。

## 公開行為與證據

Image + document

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 200,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/claude-3.py
```

[入口及斷言](../examples/claude-3.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [anthropic.com · claude 3 family](https://www.anthropic.com/news/claude-3-family)
