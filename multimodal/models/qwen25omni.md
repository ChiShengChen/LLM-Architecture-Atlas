[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](internvideo2.md)　·　[同主題下一篇](qwen3omni.md)

# Qwen2.5-Omni

MM 32　·　2025　·　語音、影片與串流

將影音片段放到共用時間座標，Thinker 生成文字並提供隱藏表示，Talker 依此產生語音。

## 原始資料與程式

- 作者論文／報告　[Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215)
- 作者程式　[QwenLM/Qwen2.5-Omni](https://github.com/QwenLM/Qwen2.5-Omni)

[![Qwen2.5-Omni · TMRoPE interleaving · Text + speech](../diagrams/qwen25omni.svg)](../diagrams/qwen25omni.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可同時觀察事件判斷與說話輸出，檢查時間資訊如何影響回答。
- **限制**　影音偏移會改變指涉，首段文字出現也不代表已聽到語音。
- **建議對照**　移動撞擊聲一秒並固定所有畫面，分別記錄事件選擇與首段音訊延遲。

## 怎麼讀原文

技術報告圖 3 附近說明一個時間位置對應 40 毫秒。若把音軌提前一秒，對應位置會移動 25 格。這是編號單位，不能保證模型有同樣的時間辨別精度。

## Python 小實驗

紅盒於 0.5 秒打開，藍盒於 1.5 秒打開。按最近時間配對，將聲響提前一秒再計算。

```bash
python multimodal/demo.py qwen25omni
```

[查看 qwen25omni() 原始碼](../demo.py#L291)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "on_time": "blue",
  "earlier": "red"
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
