# TimesFM 3.0　·　原生跨變量注意力

[← 多變量、共變量與條件預測](../README.md#multi)　·　[綜述與證據](../review.md)　·　[上一篇](toto2.md)　·　[下一篇](t0.md)

**TS 24　/　2026**　·　[影片筆記 00:57](../video/README.md)　·　[下載 SVG](../diagrams/timesfm3.svg)

公開模型卡給出寬度 1,280 的混合 Transformer、變量注意力和迭代式可逆正規化，輸入與輸出片段長度分別為 32 和 64。

## 官方論文與程式

- 官方模型卡　[google/timesfm-3.0-pytorch](https://huggingface.co/google/timesfm-3.0-pytorch)
- 系列程式與使用說明　[github.com/google-research/timesfm](https://github.com/google-research/timesfm)
- 延伸　[原廠設計文章](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)

[![TimesFM 3.0 architecture](../diagrams/timesfm3.svg)](../diagrams/timesfm3.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Variate attention。實際層數與訓練、推論流程以原始資料為準。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一架構可處理單一目標和帶有歷史或已知未來共變量的輸入。 |
| 限制 | 各變量更新時間常常不同。單純按時間戳合併可能使用當時還沒發布的數字。 |
| 建議驗證 | 重播每個預測日起算時可取得的版本，與事後修正版分開回測。 |

## Python 最小實驗

三變量、每條 512 步。以 32 點輸入和 64 點輸出分塊，列出兩種注意力矩陣大小。

```bash
python timeseries/demo.py timesfm3
```

[定位到實作](../demo.py#L191)　·　[四組跨架構對照](../experiments.py)

```json
{
  "temporal": 768,
  "variate": 144,
  "output_blocks": 3
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
