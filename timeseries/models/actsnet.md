# ACTSNet　·　類別中心可以看哪些人

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[下一篇](frontal.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 58　/　2021**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/actsnet.svg)

原始碩論中的 ACTSNet 以兩條分支處理時間序列。公開重作版把多尺度卷積與注意力卷積的特徵拼接，再以到類別原型的距離分類。

## 官方論文與程式

- 臺大碩士論文　[基於注意力機制之時間序列原型卷積神經網路與傳統及量子機器學習模型應用於重度憂鬱症腦波之經顱磁刺激抗憂鬱療效預測與分析](https://tdr.lib.ntu.edu.tw/handle/123456789/82206)
- 作者架構重作版　[github.com/ChiShengChen/ACTSNetv1](https://github.com/ChiShengChen/ACTSNetv1)
- Chi-Sheng Chen　獨立作者
- 延伸　[後續小樣本研究的分組與統計程式，獨立於碩論](https://github.com/ChiShengChen/ACTSNet-EEG-sample-efficiency)

[![ACTSNet architecture](../diagrams/actsnet.svg)](../diagrams/actsnet.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Training support only。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以固定特徵，單獨替換原型頭與一般線性頭，檢查少量標記下的差異。 |
| 限制 | 測試標籤若被用來計算類別中心，評估答案便已滲入特徵。作者庫另有標成棄用的評估路徑。 |
| 建議驗證 | 先按人切分，只用訓練人建立原型。打亂測試標籤，確認推論分數逐筆不變。 |

## Python 最小實驗

一維等權類別原型。固定訓練支援集，對照把測試答案錯誤納入原型的影響。

```bash
python timeseries/demo.py actsnet
```

[定位到實作](../demo.py#L429)　·　[四組跨架構對照](../experiments.py)

```json
{
  "train_only": [
    2.56,
    1.96
  ],
  "leaked_if_label_0": [
    1.137778,
    1.96
  ],
  "leaked_if_label_1": [
    2.56,
    0.871111
  ]
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
