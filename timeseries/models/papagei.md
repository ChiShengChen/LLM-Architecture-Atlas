# PaPaGei-S　·　光學脈波和心電有何不同

[← 跨訊號、光學脈波與睡眠](../README.md#bio)　·　[綜述與證據](../review.md)　·　[上一篇](biot.md)　·　[下一篇](sleepfm.md)

**TS 53　/　2024**　·　[影片筆記 01:54](../video/README.md)　·　[下載 SVG](../diagrams/papagei.svg)

用光體積變化訊號學脈波形態，以形狀相關描述建立學習目標。PPG 提供與電訊號不同的觀測途徑。

## 官方論文與程式

- 原始論文　[PaPaGei · Open Foundation Models for Optical Physiological Signals](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7871f51d332c8661cc729539d7987b21-Abstract-Conference.html)
- 作者程式　[github.com/Nokia-Bell-Labs/papagei-foundation-model](https://github.com/Nokia-Bell-Labs/papagei-foundation-model)

[![PaPaGei-S architecture](../diagrams/papagei.svg)](../diagrams/papagei.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Pulse descriptors。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 便於比較形態相似性與同一受試者配對各自提供的訊號。 |
| 限制 | 光學訊號會受感測器位置與移動影響，不能把其峰值直接當成 ECG 的時間戳。 |
| 建議驗證 | 在合成配對上保持相同週期，給光學峰固定延遲，分別計算間隔誤差和時間誤差。 |

## Python 最小實驗

把每個合成脈波延後 180 毫秒。間隔相同能否代表時間已對齊？

```bash
python timeseries/demo.py papagei
```

[定位到實作](../demo.py#L390)　·　[四組跨架構對照](../experiments.py)

```json
{
  "common_intervals": true,
  "time_error_ms": 180
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
