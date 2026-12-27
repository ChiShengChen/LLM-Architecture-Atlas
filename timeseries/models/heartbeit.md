# HeartBEiT　·　只有心電圖圖片時怎麼做

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](clocs.md)　·　[下一篇](stmem.md)

**TS 41　/　2023**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/heartbeit.svg)

以畫成圖片的心電圖做遮罩視覺建模，學習從周圍圖塊預測消失的離散視覺標記，再接任務頭。

## 官方論文與程式

- 原始論文　[A foundational vision transformer improves diagnostic performance for electrocardiograms](https://www.nature.com/articles/s41746-023-00840-9)
- 作者微調與載入程式　[github.com/akhilvaid/HeartBEiT](https://github.com/akhilvaid/HeartBEiT)

[![HeartBEiT architecture](../diagrams/heartbeit.svg)](../diagrams/heartbeit.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Visual tokenizer。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以研究無法取得原始時間序列時，列印或掃描版面保留多少線索。 |
| 限制 | 格線、紙速、增益和院區版型都可能改變視覺特徵。 |
| 建議驗證 | 把同一條數位波形畫成不同網格密度與欄位排列，量測特徵漂移。 |

## Python 最小實驗

同一條曲線在兩種製圖速度下占幾個像素？固定每毫米四個像素。

```bash
python timeseries/demo.py heartbeit
```

[定位到實作](../demo.py#L305)　·　[四組跨架構對照](../experiments.py)

```json
{
  "25_mm_s": 10,
  "50_mm_s": 20
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
