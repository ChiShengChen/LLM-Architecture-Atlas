# ACTSNet v2　·　頻帶融合與分類幾何怎麼分開看

[← EEG 專題延伸研究與系統](../README.md#eegwork)　·　[綜述與證據](../review.md)　·　[上一篇](spdeeg.md)　·　[下一篇](ctgrn.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 68　/　2026**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/actsnet2.svg)

此頁依公開程式版本整理。各通道頻帶片段經融合及圖運算，再以 FreqLens 處理頻域特徵，池化後在雙曲空間比較類別原型。

## 官方論文與程式

- 專案技術文件　[ACTSNet v2 — Frequency-Aware Interpretable EEG / Time Series Classification](https://github.com/ChiShengChen/ACTSNetv2/blob/0f469249aef6877583823954a32420858642945e/README.md)
- 作者專案，未確認獨立 v2 論文　[github.com/ChiShengChen/ACTSNetv2](https://github.com/ChiShengChen/ACTSNetv2)
- Chi-Sheng Chen　專案維護者
- 延伸　[前身的學位論文](https://tdr.lib.ntu.edu.tw/handle/123456789/82206)

[![ACTSNet v2 architecture](../diagrams/actsnet2.svg)](../diagrams/actsnet2.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Poincare distance。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 具備頻帶、通道圖、頻率濾波與原型距離等可分開替換的模組。 |
| 限制 | 多個元件同時改動會混淆貢獻。靠近球邊界時，雙曲距離對半徑很敏感。原碩論只對應前身。 |
| 建議驗證 | 用相同切分與投影寬度先比較兩種距離，再個別移除圖層與頻率濾波，檢查半徑分布是否靠近邊界。 |

## Python 最小實驗

在一維單位龐加萊球內，兩組同樣相距 0.05 的點，雙曲距離如何改變？

```bash
python timeseries/demo.py actsnet2
```

[定位到實作](../demo.py#L536)　·　[四組跨架構對照](../experiments.py)

```json
{
  "near_center": 0.100083,
  "near_boundary": 0.719123
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
