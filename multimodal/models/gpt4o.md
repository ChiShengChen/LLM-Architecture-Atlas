[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](gemini15.md)　·　[同主題下一篇](opus56.md)　·　[主圖鑑對照](../../models/gpt-4o.md)

# GPT-4o

MM 22　·　2024　·　閉源服務的可觀察行為

系統卡描述端到端跨模態訓練。各歷史產品與 API 的語音輸出支援有別，圖不推測編碼器或專家數。

## 原始資料與程式

- 官方系統卡　[GPT-4o System Card](https://arxiv.org/abs/2410.21276)
- 官方 SDK　[openai/openai-python](https://github.com/openai/openai-python)

[![GPT-4o · Public I/O contract · Text or audio by mode](../diagrams/gpt4o.svg)](../diagrams/gpt4o.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　可以研究聲學語氣如何改變同一段文字的回答。
- **限制**　中間表示不公開，語氣、轉錄和生成錯誤難以從單次輸出分離。
- **建議對照**　保持逐字稿完全相同，只改說話語氣，另做純文字對照，記錄具體服務版本。

## Python 小實驗

兩段人造聲音的字稿一樣、頻率走向相反。以過零次數檢查純文字會遺失的線索。

```bash
python multimodal/demo.py gpt4o
```

[查看 gpt4o() 原始碼](../demo.py#L216)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "same_transcript": true,
  "rising": 24,
  "falling": -24
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
