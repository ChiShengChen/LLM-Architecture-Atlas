[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題上一篇](brainomni.md)　·　[同主題下一篇](leaf.md)

# MedGemma 1.5 · 4B

MM 37　·　2026　·　生醫圖像與電生理

將醫學影像表徵接入語言模型，可研究多張 CT 或 MR 切片、病理影像和文件的問答。以模型卡所列預處理為準。

## 原始資料與程式

- 官方模型卡　[MedGemma 1.5 · 4B · 官方模型卡](https://huggingface.co/google/medgemma-1.5-4b-it)
- 官方範例　[Google-Health/medgemma](https://github.com/Google-Health/medgemma)

[![MedGemma 1.5 · 4B · Projected visual tokens · Text response](../diagrams/medgemma15.svg)](../diagrams/medgemma15.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　能對照多張影像、單張影像與文字條件的增量資訊。
- **限制**　取樣或縮小可能漏掉局部線索，需按院區和影像來源分開評估。
- **建議對照**　依個案隔離，再比較有序、逆序和抽稀切片，固定影像數做順序對照。

## Python 小實驗

用 12 張人造切片中的一個亮點，掃描每隔三張取一張的不同起點，檢查可見性。

```bash
python multimodal/demo.py medgemma15
```

[查看 medgemma15() 原始碼](../demo.py#L334)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "all_slices": 1,
  "with_stride_3": [
    0,
    1,
    0
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
