[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](astra.md)　·　[同主題下一篇](geminiomni.md)　·　[主圖鑑對照](../../models/gemini-4-live.md)

# Gemini 4 Live

MM 47　·　2026　·　閉源服務的可觀察行為

以連續會話中的語音和畫面為輸入，追蹤打斷、換畫面與第一個可聽回應的時間。

## 原始資料與程式

- 官方模型卡　[Gemini 4 Live · 官方模型卡](https://deepmind.google/models/model-cards/gemini-4-audio)
- 官方 SDK　[googleapis/python-genai](https://github.com/googleapis/python-genai)

[![Gemini 4 Live · Live session · Streaming speech](../diagrams/geminilive.svg)](../diagrams/geminilive.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　可以把互動速度與回答品質分開量測。
- **限制**　緩衝、網路和服務端延遲交織，端到端量測無法辨識是哪一層造成。
- **建議對照**　固定網路與錄音，改變語音切入位置，分開統計中斷反應和重新回答時間。

## Python 小實驗

用虛構打斷時刻、舊聲音停止和新回答首包的事件記錄，分開計算兩種時間。

```bash
python multimodal/demo.py geminilive
```

[查看 geminilive() 原始碼](../demo.py#L402)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "stop_ms": [
    90,
    120
  ],
  "reply_ms": [
    470,
    560
  ]
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
