[← 全部模型](../README.md)　·　[上一篇](gemini-35.md)　·　[下一篇](claude-5.md)　·　[研究比較](../docs/survey.md)

# Claude Fable 5

139　/　2026　/　Anthropic　/　**公開介面／訓練流程**

以公開的 Fable 5 作能力介面範例。與 Mythos 同次發布並不構成兩者權重或層數相同的證據。

## 官方論文與程式

- **系統卡**　[Claude Fable 5 & Claude Mythos 5 System Card](https://assets.claude.com/2f9323abbcc4abe219577539efe19a623c9ca2bd.pdf)
- **Python SDK**　[Anthropic · anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **原廠索引**　[Anthropic · Model system cards](https://www.anthropic.com/system-cards)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/claude-fable-5.py)

[![Claude Fable 5 · Extended agent work](../diagrams/claude-fable-5.svg)](../diagrams/claude-fable-5.svg)

## 適合與限制

- **優點**　可在需要反覆驗證的長題上研究增加資源是否值得。
- **限制**　公開使用條件和模型配置會影響比較，不能把另一部署的成績直接移來。

## 公開行為與證據

Complex task

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用有限枚舉和整數平方根交叉驗證最小整數解。未觀測供應商內部推理。

```bash
python examples/claude-fable-5.py
```

[入口及斷言](../examples/claude-fable-5.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 其他查核來源

1. [anthropic.com · claude fable 5 mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5)
