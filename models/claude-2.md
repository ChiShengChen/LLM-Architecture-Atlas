[← 全部模型](../README.md)　·　[上一篇](claude.md)　·　[下一篇](gemini-1.md)　·　[研究比較](../docs/survey.md)

# Claude 2

034　/　2023　/　Anthropic　/　**公開介面／訓練流程**

以 100K 輸入長度作代表，把同一份材料中的答案搬到不同位置比較。

[![Claude 2 · Document analysis](../diagrams/claude-2.svg)](../diagrams/claude-2.svg)

## 適合與限制

- **優點**　一次閱讀長資料可保留段落間連結，減少切段摘要遺漏。
- **限制**　文件互相矛盾時長度無法決定何者可信，答案應能指出依據。

## 公開行為與證據

Long text

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 100,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。

```bash
python examples/claude-2.py
```

[入口及斷言](../examples/claude-2.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [anthropic.com · claude 2](https://www.anthropic.com/news/claude-2)
