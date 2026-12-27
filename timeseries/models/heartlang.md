# HeartLang　·　一拍是一個詞嗎

[← ECG 心電訊號與波形](../README.md#ecg)　·　[綜述與證據](../review.md)　·　[上一篇](merl.md)　·　[下一篇](xecg.md)

**TS 47　/　2025**　·　[影片筆記 01:35](../video/README.md)　·　[下載 SVG](../diagrams/heartlang.svg)

先依 QRS 定位建立心搏片段，再用離散詞彙和遮罩預訓練學習局部形狀與心搏序列。

## 官方論文與程式

- 原始論文　[Reading Your Heart: Learning ECG Words and Sentences via Pre-training ECG Language Model](https://arxiv.org/abs/2502.10707)
- 作者程式　[github.com/PKUDigitalHealth/HeartLang](https://github.com/PKUDigitalHealth/HeartLang)

[![HeartLang architecture](../diagrams/heartlang.svg)](../diagrams/heartlang.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Beat alignment。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 事件對齊可以減少固定視窗恰好切斷尖峰的影響。 |
| 限制 | 前端漏掉或重複定位一次，後續詞元和心搏間隔都會跟著改變。 |
| 建議驗證 | 手動刪除一個定位點與插入一個假點，觀察相鄰間隔的誤差如何傳遞。 |

## Python 最小實驗

每毫秒一點。三個等間隔合成脈衝，分別擷取峰距與中間一拍的半高寬。

```bash
python timeseries/demo.py heartlang
```

[定位到實作](../demo.py#L349)　·　[四組跨架構對照](../experiments.py)

```json
{
  "narrow": {
    "rr_ms": [
      800,
      800
    ],
    "fwhm_ms": 41
  },
  "wide": {
    "rr_ms": [
      800,
      800
    ],
    "fwhm_ms": 87
  }
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
