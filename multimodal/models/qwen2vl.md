[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](llava15.md)　·　[同主題下一篇](pixtral.md)

# Qwen2-VL · 7B

MM 27　·　2024　·　視覺與語言的連接

依解析度分配視覺位置。以時間、高與寬組成旋轉位置，視覺端合併相鄰四個圖塊再傳入文字主幹。

## 原始資料與程式

- 作者論文／報告　[Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution](https://arxiv.org/abs/2409.12191)
- 系列程式　[QwenLM/Qwen3-VL](https://github.com/QwenLM/Qwen3-VL)
- 補充　[7B 設定檔](https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct/blob/main/config.json)

[![Qwen2-VL · 7B · 2 × 2 patch merger · Text answer](../diagrams/qwen2vl.svg)](../diagrams/qwen2vl.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　小圖較省位置，高解析度圖能分配較多細節。
- **限制**　不同長寬比讓批次長度難預估，還需考慮處理器縮放與影片取樣。
- **建議對照**　控制同一頁面的字高，以處理後尺寸列出閱讀正確率和實際位置數。

## 怎麼讀原文

表 7 中，固定 576 個位置的 OCRBench 是 828，固定 3,136 個是 786，動態分配平均 1,924 個則是 866。同批設定的 InfoVQA 驗證分數依序為 65.72、77.27、75.89。選擇解析度前應先定義任務。

## Python 小實驗

假設處理後方圖可整除步幅，比較 14 像素圖塊在 2 × 2 合併前後的數量。

```bash
python multimodal/demo.py qwen2vl
```

[查看 qwen2vl() 原始碼](../demo.py#L255)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "224": [
    256,
    64
  ],
  "448": [
    1024,
    256
  ],
  "896": [
    4096,
    1024
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
