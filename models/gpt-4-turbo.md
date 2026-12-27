[← 全部模型](../README.md)　·　[上一篇](gpt-4.md)　·　[下一篇](claude.md)　·　[研究比較](../docs/survey.md)

# GPT-4 Turbo

032　/　2023　/　OpenAI　/　**公開介面／訓練流程**

DevDay 公布的 128K 版本能接收多份文件，適合測試證據的位置與順序。

## 官方論文與程式

- **版本公告**　[GPT-4 Turbo · 發布說明](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)
- **家族論文**　[GPT-4 Technical Report](https://arxiv.org/abs/2303.08774)

GPT-4 的報告可作背景，Turbo 的版本差異以公告為準。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-4-turbo.py)

[![GPT-4 Turbo · Long-context API](../diagrams/gpt-4-turbo.svg)](../diagrams/gpt-4-turbo.svg)

## 適合與限制

- **優點**　可以在同一輪引用多個章節，不必每段都先摘要。
- **限制**　可接收 128K 不保證中段證據能被找回，輸出也要預留空間。

## 公開行為與證據

Long documents

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 128,000 |

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以項目數模擬有限預算，檢查截斷後仍能找到的最大值。這裡的項目不等於供應商 token。

```bash
python examples/gpt-4-turbo.py
```

[入口及斷言](../examples/gpt-4-turbo.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
