[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](geminilive.md)　·　[同主題下一篇](nanobanana3.md)

# Gemini Omni Flash

MM 48　·　2026　·　閉源服務的可觀察行為

把視聽參考素材和提示轉成帶聲音的影片。圖僅描述公開支援的模態集合，允許組合依實際介面而定。

## 原始資料與程式

- 官方模型卡　[Gemini Omni Flash · 官方模型卡](https://deepmind.google/models/model-cards/gemini-omni-flash/)
- 官方 SDK　[googleapis/python-genai](https://github.com/googleapis/python-genai)

[![Gemini Omni Flash · Media conditions · Video with audio](../diagrams/geminiomni.svg)](../diagrams/geminiomni.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　可以把畫面延續性和音效同步放在同一段生成結果中驗證。
- **限制**　生成結果會變動，單一漂亮樣本容易掩蓋時間漂移。
- **建議對照**　重複生成含明顯碰撞的短片，分開報告碰撞有無、聲音有無和事件時差。

## Python 小實驗

對虛構的畫面與音軌事件，漏掉的音效另計，避免把缺值當作完美同步。

```bash
python multimodal/demo.py geminiomni
```

[查看 geminiomni() 原始碼](../demo.py#L409)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "missing": 1,
  "signed_ms": 10,
  "mae_ms": 30
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
