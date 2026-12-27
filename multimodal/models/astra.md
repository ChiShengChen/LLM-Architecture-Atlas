[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](opus56.md)　·　[同主題下一篇](geminilive.md)　·　[主圖鑑對照](../../models/gpt-63-astra.md)

# GPT-6.3 Astra

MM 46　·　2026　·　閉源服務的可觀察行為

以文字、影像和聲音進入文字回答的公開路徑為研究單位。服務版本與可接受的媒體格式需一併保存。

## 原始資料與程式

- 官方系統卡　[GPT-6.3 Astra · 官方系統卡](https://deploymentsafety.openai.com/gpt-6-3-astra)
- 官方 SDK　[openai/openai-python](https://github.com/openai/openai-python)
- 補充　[模型介面文件](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

[![GPT-6.3 Astra · Multimodal request · Text response](../diagrams/astra.svg)](../diagrams/astra.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　能用文字和聲畫互相矛盾的題目研究證據採信。
- **限制**　模型內部路徑未公開，回答理由無法單獨證明實際使用了哪一個模態。
- **建議對照**　將文字提示和語音各自獨立翻轉，以四格設計量測答案更依賴哪個來源。

## Python 小實驗

用虛構四格答覆計算兩個模態的主效應。列是文字、欄是聲音，數值為指定答案出現比率。

```bash
python multimodal/demo.py astra
```

[查看 astra() 原始碼](../demo.py#L394)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "text_effect": 0.2,
  "audio_effect": 0.6,
  "interaction": 0.0
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
