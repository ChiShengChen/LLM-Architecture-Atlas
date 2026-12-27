# MIND-EEG · Base　·　座標和秒數如何跨配置

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](eegjepa.md)　·　[下一篇](brainomni2.md)

**TS 38　/　2026**　·　[影片筆記 01:16](../video/README.md)　·　[下載 SVG](../diagrams/mindeeg.svg)

官方 Base 範例把三個通道、四秒、每秒 200 點的輸入轉成 12 個寬 512 的詞元，也可以整合成單一 512 維向量。時間以秒表示。

## 官方論文與程式

- 原始論文　[MIND-EEG: Scaling EEG Foundation Models with 800k Hours of Heterogeneous Data](https://arxiv.org/abs/2612.24072)
- 模型卡與特徵擷取範例　[huggingface.co/OrangeJuicy/mind-eeg](https://huggingface.co/OrangeJuicy/mind-eeg)

[![MIND-EEG · Base architecture](../diagrams/mindeeg.svg)](../diagrams/mindeeg.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Named electrodes。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 可比較逐區塊表示和整段池化對時間定位的影響。 |
| 限制 | 池化會隱藏事件出現在哪裡，雙極通道名稱與訊號順序也要一致。 |
| 建議驗證 | 固定片段內波形，把事件移到不同秒，對照整段分類與逐秒定位。 |

## Python 最小實驗

依官方 Base 範例計算形狀，對照逐秒詞元與整段池化輸出的元素數。

```bash
python timeseries/demo.py mindeeg
```

[定位到實作](../demo.py#L284)　·　[四組跨架構對照](../experiments.py)

```json
{
  "input": [
    3,
    800
  ],
  "token_shape": [
    12,
    512
  ],
  "elements": 6144,
  "pooled_elements": 512
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
