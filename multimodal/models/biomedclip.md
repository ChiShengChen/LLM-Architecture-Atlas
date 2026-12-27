[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](merl.md)

# BiomedCLIP

MM 14　·　2023　·　生醫圖像與電生理

藉由約一千五百萬組文獻圖與圖說對齊生醫術語和視覺內容，資料也包含曲線圖及多面板圖。

## 原始資料與程式

- 作者論文／報告　[BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs](https://arxiv.org/abs/2303.00915)
- 模型卡與用法　[microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)

[![BiomedCLIP · Shared embedding space · Figure retrieval](../diagrams/biomedclip.svg)](../diagrams/biomedclip.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　可用自然語言搜尋論文插圖，建立領域檢索基線。
- **限制**　圖說、面板標記和出版格式可能形成捷徑。論文圖片與院內原始影像分布不同。
- **建議對照**　以論文為單位切分，再遮掉面板字母與圖中文字，觀察檢索變化。

## Python 小實驗

第三維代表面板字母的捷徑。移除後比較內容相符和版面相符兩個候選的名次。

```bash
python multimodal/demo.py biomedclip
```

[查看 biomedclip() 原始碼](../demo.py#L163)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "with_letter": [
    0.316228,
    0.848528
  ],
  "content_only": [
    1.0,
    0.0
  ]
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
