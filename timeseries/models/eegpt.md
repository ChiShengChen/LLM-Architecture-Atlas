# EEGPT　·　重建原始波形還是預測表示

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](labram.md)　·　[下一篇](cbramod.md)

**TS 30　/　2024**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/eegpt.svg)

以遮罩下的時空表示對齊搭配重建。目標分支提供較高層語境，訊號分支保留低層資訊。

## 官方論文與程式

- 原始論文　[EEGPT · Pretrained Transformer for Universal and Reliable Representation of EEG Signals](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4540d267eeec4e5dbd9dae9448f0b739-Abstract-Conference.html)
- 作者程式　[github.com/BINE022/EEGPT](https://github.com/BINE022/EEGPT)

[![EEGPT architecture](../diagrams/eegpt.svg)](../diagrams/eegpt.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Target encoder。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可以在同一骨幹下比較兩種預訓練目標。 |
| 限制 | 目標表示若也含干擾，對齊可能把干擾一起學進來。 |
| 建議驗證 | 固定遮罩模式，只關閉對齊或重建其中一項，在新受試者上重測。 |

## Python 最小實驗

以均值當簡化教師，對照表示對齊與逐點重建兩種誤差。

```bash
python timeseries/demo.py eegpt
```

[定位到實作](../demo.py#L236)　·　[四組跨架構對照](../experiments.py)

```json
{
  "alignment": 0,
  "reconstruction": 4
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
