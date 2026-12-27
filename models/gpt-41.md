[← 全部模型](../README.md)　·　[上一篇](gpt-45.md)　·　[下一篇](o3.md)　·　[研究比較](../docs/survey.md)

# GPT-4.1

085　/　2025　/　OpenAI　/　**公開介面／訓練流程**

原廠以約一百萬詞元的長輸入、寫程式及指令遵循為重點。評估可把修改要求與來源分散放置。

[![GPT-4.1 · Long-context coding](../diagrams/gpt-41.svg)](../diagrams/gpt-41.svg)

## 適合與限制

- **優點**　可直接對照多個模組間的相依關係，減少手動切檔。
- **限制**　大量不相關檔案會增加預填成本，仍要用單元測試確認變更範圍。

## 公開行為與證據

Repository + request

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。

```bash
python examples/gpt-41.py
```

[入口及斷言](../examples/gpt-41.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [openai.com · gpt 4 1](https://openai.com/index/gpt-4-1/)
