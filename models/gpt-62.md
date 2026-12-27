[← 全部模型](../README.md)　·　[上一篇](gpt-61-terra.md)　·　[下一篇](gpt-62-sol.md)　·　[研究比較](../docs/survey.md)

# GPT-6.2 Astra

131　/　2026　/　OpenAI　/　**公開介面／訓練流程**

選擇多文件修改作代表任務，檢查局部修改是否同步反映在後續引用。

[![GPT-6.2 Astra · Document and code edits](../diagrams/gpt-62.svg)](../diagrams/gpt-62.svg)

## 適合與限制

- **優點**　能用同一系列處理程式與配套說明，便於跨檔一致性測試。
- **限制**　跨檔修改增加非預期差異，驗收應檢查不該改動的內容。

## 公開行為與證據

Project + review

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用偶數長度的中位數測試，抓出只取右邊中項的常見錯誤。

```bash
python examples/gpt-62.py
```

[入口及斷言](../examples/gpt-62.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [openai.com · introducing gpt 6 2 astra sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
