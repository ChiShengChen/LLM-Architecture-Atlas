[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](gpt4o.md)　·　[主圖鑑對照](../../models/gemini-15.md)

# Gemini 1.5 Pro

MM 18　·　2024　·　閉源服務的可觀察行為

技術報告提供長上下文實驗與 MoE 資訊。圖保留跨模態介面，略去未公布的時序壓縮和逐層融合細節。

## 原始資料與程式

- 作者論文／報告　[Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context](https://arxiv.org/abs/2403.05530)
- 官方 SDK　[googleapis/python-genai](https://github.com/googleapis/python-genai)

[![Gemini 1.5 Pro · Long multimodal context · Text response](../diagrams/gemini15.svg)](../diagrams/gemini15.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　可把定位事件和讀長逐字稿放在同一請求中研究。
- **限制**　找回單一片段不足以證明能整合跨時段證據。
- **建議對照**　控制線索位於前、中、後，分開測單線索搜尋與必須結合兩段的問題。

## Python 小實驗

把兩個線索放在序列兩端，比較局部視窗與完整上下文能否同時讀到它們。

```bash
python multimodal/demo.py gemini15
```

[查看 gemini15() 原始碼](../demo.py#L189)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "8": [
    false,
    true
  ],
  "32": [
    false,
    true
  ],
  "64": [
    true,
    true
  ]
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
