[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](geminiomni.md)

# Nano Banana 3

MM 49　·　2026　·　閉源服務的可觀察行為

以圖片與修改指令為輸入，檢視輸出影像和文字。模型卡提供能力邊界，內部去噪或詞元設計未由介面決定。

## 原始資料與程式

- 官方模型卡　[Nano Banana 3 · 官方模型卡](https://deepmind.google/models/model-cards/nano-banana-3/)
- 官方 SDK　[googleapis/python-genai](https://github.com/googleapis/python-genai)

[![Nano Banana 3 · Edit request · Image / text](../diagrams/nanobanana3.svg)](../diagrams/nanobanana3.svg)

虛線標記公開服務的邊界。SDK 是供應商的用戶端，未公布的層數、編碼器和模型權重均不推定。實際支援依版本和端點而定。

## 優點與限制

- **優點**　可用局部編輯檢查指令遵循和保留原始內容的能力。
- **限制**　全圖相似度可能掩蓋指定區域根本沒變，也可能漏掉背景被破壞。
- **建議對照**　以固定遮罩分別報告遮罩內修改成功與遮罩外變動，加入無修改指令作基線。

## Python 小實驗

在四格圖像編輯題中分開統計目標修改與背景漂移，避免未修改的輸入因全圖相似而勝出。

```bash
python multimodal/demo.py nanobanana3
```

[查看 nanobanana3() 原始碼](../demo.py#L416)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "unchanged": {
    "edit_error": 1,
    "drift": 0
  },
  "edited": {
    "edit_error": 0,
    "drift": 0.1
  }
}
```

在本機分析合成輸入或假設的輸出記錄，不會呼叫服務。上方「建議對照」需要另備真實資料或模型，並未在此執行。
