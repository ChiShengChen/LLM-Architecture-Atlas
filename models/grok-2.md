[← 全部模型](../README.md)　·　[上一篇](gemini-15.md)　·　[下一篇](gemini-2.md)　·　[研究比較](../docs/survey.md)

# Grok-2 Beta

058　/　2024　/　xAI　/　**公開介面／訓練流程**

此處記錄 Grok-2 Beta 發布時提供的問答和資訊歸納服務。xAI 後來另釋出 Grok 2 權重，兩者是否為完全相同的檢查點未確認。

## 官方論文與程式

- **版本公告**　[Grok-2 Beta · 發布說明](https://x.ai/news/grok-2)
- **Python SDK**　[xAI · xai-sdk-python](https://github.com/xai-org/xai-sdk-python)
- **同系列釋出**　[xAI · 另行釋出的 Grok 2 權重與 SGLang 指令](https://huggingface.co/xai-org/grok-2)

此頁討論當年的 Beta 服務。另附 xAI 後續釋出的 Grok 2，同系列權重與 Beta 端點的對應未確認。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/grok-2.py)

[![Grok-2 Beta · Assistant response](../diagrams/grok-2.svg)](../diagrams/grok-2.svg)

## 適合與限制

- **優點**　可和初代基座比較部署後的指令完成度。
- **限制**　歷史排序混合不同版本的對話偏好，不能當成內部架構的消融實驗。

## 公開行為與證據

Question + evidence

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

用固定欄位測試 JSON 型別，把數字字串列為反例。

```bash
python examples/grok-2.py
```

[入口及斷言](../examples/grok-2.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。
