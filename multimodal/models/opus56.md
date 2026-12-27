[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](gpt4o.md)　·　[同主題下一篇](astra.md)　·　[主圖鑑對照](../../models/claude-opus-56.md)

# Claude Opus 5.6

MM 45　·　2026　·　閉源服務的可觀察行為

以文件和圖表閱讀為用例。公開介面可驗證圖片與問題的輸入，沒有足夠資料畫出逐層圖像處理程序。

## 原始資料與程式

- 官方發表文　[Claude Opus 5.6 · 官方發表文](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
- 官方 SDK　[anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- 補充　[系統卡索引](https://www.anthropic.com/system-cards)

[![Claude Opus 5.6 · Document question · Text answer](../diagrams/opus56.svg)](../diagrams/opus56.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　可直接做相同頁面的裁切、縮放和版面對照。
- **限制**　圖表辨識與文字推論混在回答中，需要另外取得證據位置。
- **建議對照**　交換兩個圖例的顏色，固定曲線和題目，追蹤答案與定位是否一致改變。

## Python 小實驗

固定兩條曲線的高低，交換圖例。正確參照答案要變化，只背顏色的固定基線會失敗。

```bash
python multimodal/demo.py opus56
```

[查看 opus56() 原始碼](../demo.py#L386)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "targets": [
    "A",
    "B"
  ],
  "constant_A_hits": 1
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
