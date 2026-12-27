[← 全部模型](../README.md)　·　[上一篇](mamba.md)　·　[下一篇](gpt-4-turbo.md)　·　[研究比較](../docs/survey.md)

# GPT-4

031　/　2023　/　OpenAI　/　**公開介面／訓練流程**

技術報告揭露 Transformer 式預測與多模態輸入，刻意省略模型尺寸和內部配置。圖保留單一未知核心。

## 官方論文與程式

- **論文／技術報告**　[GPT-4 Technical Report](https://arxiv.org/abs/2303.08774)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)

此連結是供應商的用戶端程式。模型內部實作未附，歷史端點也可能已停用。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-4.py)

[![GPT-4 · Multimodal Transformer](../diagrams/gpt-4.svg)](../diagrams/gpt-4.svg)

## 適合與限制

- **優點**　圖片與文字能一起構成題目，便於把圖中數值和文字規則相互核對。
- **限制**　難以從外部區分讀圖錯誤與後續推理錯誤，須另做文字轉錄對照。

## 公開行為與證據

Text + image

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

以圖表轉錄測試欄位方向和差值。未送入真實圖片，無法評估視覺辨識。

```bash
python examples/gpt-4.py
```

[入口及斷言](../examples/gpt-4.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
