[← 多模態綜述](../README.md)　·　[證據與實驗設計](../review.md)　·　[同主題下一篇](whisper.md)

# AV-HuBERT

MM 07　·　2022　·　語音、影片與串流

把嘴形與聲音沿時間對齊，以遮罩片段的叢集標籤為訓練目標，反覆更新隱藏單元。

## 原始資料與程式

- 作者論文／報告　[Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](https://arxiv.org/abs/2201.02184)
- 作者程式　[facebookresearch/av_hubert](https://github.com/facebookresearch/av_hubert)

[![AV-HuBERT · Time-aligned fusion · Cluster predictions](../diagrams/avhubert.svg)](../diagrams/avhubert.svg)

由下往上讀。左圖選取一條主要資料流或訓練路徑，右圖放大一項機制。圖塊和箭頭數量僅示意。

## 優點與限制

- **優點**　在聲音受干擾時，嘴形能補充發音線索。
- **限制**　嘴部裁切失準或影音延遲都會污染監督。
- **建議對照**　用固定噪聲分別做音軌平移、遮嘴和原始輸入，繪出字錯率對延遲的曲線。

## Python 小實驗

隱去中間音訊，以嘴形峰值預測二元叢集。改成延遲一格後，監督標記相同但線索改變。

```bash
python multimodal/demo.py avhubert
```

[查看 avhubert() 原始碼](../demo.py#L111)　·　[全套合成結果](../synthetic.jsonl)

```json
{
  "target": 1,
  "sync_id": 1,
  "delayed_id": 0
}
```

只重現上述運算或測試設計，沒有載入模型權重。上方「建議對照」需要另備真實資料或模型，並未在此執行。
