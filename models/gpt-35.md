[← 全部模型](../README.md)　·　[上一篇](instructgpt.md)　·　[下一篇](pythia.md)　·　[研究比較](../docs/survey.md)

# GPT-3.5 · ChatGPT launch

018　/　2022　/　OpenAI　/　**公開介面／訓練流程**

以原始 ChatGPT 的 GPT-3.5 系列為範圍，訓練用示範對話及人類排序，對話歷史是應用層輸入。

## 官方論文與程式

- **版本公告**　[GPT-3.5 · ChatGPT launch · 發布說明](https://openai.com/index/chatgpt/)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)
- **方法背景**　[Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)

初版 ChatGPT 的發布說明引用 InstructGPT 的方法。這兩份文件描述不同模型。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-35.py)

[![GPT-3.5 · ChatGPT launch · Dialogue with feedback](../diagrams/gpt-35.svg)](../diagrams/gpt-35.svg)

## 適合與限制

- **優點**　多輪追問可以延用先前指定的格式與條件。
- **限制**　較舊的對話若被裁掉，模型可能忽略先前限制。精確網路尺寸未公開。

## 公開行為與證據

Conversation turns

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

檢查多輪中的後續更正是否取代過期數字。

```bash
python examples/gpt-35.py
```

[入口及斷言](../examples/gpt-35.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
