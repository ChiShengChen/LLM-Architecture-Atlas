[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](gemma4unified.md)　·　[主圖鑑對照](../../models/qwen-4.md)

# Qwen4 · 35B-A3B

MM 42　·　2026　·　視覺與語言的連接

此版設定檔的視覺中間層索引清單為空。雖然圖塊與合併尺寸和 Qwen3-VL 範例相同，仍要分別核對接線。

## 原始資料與程式

- 官方模型卡　[Qwen4 · 35B-A3B · 官方模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- 官方專案與範例　[QwenLM/Qwen4](https://github.com/QwenLM/Qwen4)
- 補充　[35B-A3B 設定檔](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json)

[![Qwen4 · 35B-A3B · 2 × 2 spatial merger · Text answer](../diagrams/qwen4.svg)](../diagrams/qwen4.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可固定視覺位置預算，研究不同文字主幹讀取同一文件的結果。
- **限制**　文字規模、訓練資料和路由也變了，兩個成品差異無法直接歸因於中間注入。
- **建議對照**　用相同處理後尺寸先核對位置數，若要估計注入的效果再回到同一權重內消融。

## Python 小實驗

對比兩個設定檔的合併位置及額外中間層數。空清單不等於不使用圖像。

```bash
python multimodal/demo.py qwen4
```

[查看 qwen4() 原始碼](../demo.py#L366)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "qwen3vl": {
    "positions": 196,
    "intermediate_rows": 588
  },
  "qwen4": {
    "positions": 196,
    "intermediate_rows": 0
  }
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
