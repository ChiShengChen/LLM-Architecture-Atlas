[← 全部模型](../README.md)　·　[上一篇](grok-3.md)　·　[下一篇](claude-4.md)　·　[研究比較](../docs/survey.md)

# Gemini 2.5 Pro

093　/　2025　/　Google　/　**公開介面／訓練流程**

Google 將此版定位成會投入推理計算的模型。將圖像觀測和數值推導拆成有真值的步驟。

[![Gemini 2.5 Pro · Thinking model](../diagrams/gemini-25.svg)](../diagrams/gemini-25.svg)

## 適合與限制

- **優點**　在多步題可先整合來源，再用外部解答器檢查答案。
- **限制**　若只驗最終結果，方向相反的兩個中間錯誤有可能互相抵銷。

## 公開行為與證據

Multimodal problem

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/gemini-25.py
```

[入口及斷言](../examples/gemini-25.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [blog.google · gemini model thinking updates march 2025](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)
