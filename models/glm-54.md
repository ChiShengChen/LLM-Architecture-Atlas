[← 全部模型](../README.md)　·　[上一篇](muse-spark-open.md)　·　[下一篇](kimi-k31.md)　·　[研究比較](../docs/survey.md)

# GLM-5.4

112　/　2026　/　Z.ai　/　**論文或局部披露**

只重複基座中的 28 層。第二輪沿用第一輪稀疏 KV 及索引，並保留新一輪的局部視窗。整網其餘尺寸不由此推定。

[![GLM-5.4 · 28 shared layers · 2 passes](../diagrams/glm-54.svg)](../diagrams/glm-54.svg)

## 適合與限制

- **優點**　相較第二遍重建整份長快取，可以僅為新一輪附近的內容增配局部 KV。
- **限制**　第二輪遠距選擇受第一輪索引限制，28 乘 2 只涵蓋重複區段，不能當作整網深度。

## 結構與證據

Sparse attention | shared indices | Undisclosed

| 欄位 | 數值 |
|---|---:|
| 公告上下文或輸入量級 | 1,000,000 |
| 執行趟數 | 2 |
| 共用區段層數 | 28 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

以單一區塊呼叫兩遍測試權重共享。內部 FFN 使用示例值，沒有重現第二輪的跨輪 KV 重用，未知規格保持空白。

```bash
python examples/glm-54.py
```

[入口及斷言](../examples/glm-54.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 查核來源

1. [docs.z.ai · glm 5.4](https://docs.z.ai/guides/llm/glm-5.4)
2. [z.ai · glm 5.4](https://z.ai/blog/glm-5.4)
