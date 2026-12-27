[← 全部模型](../README.md)　·　[上一篇](llama.md)　·　[下一篇](falcon.md)　·　[研究比較](../docs/survey.md)

# RWKV-4 · 430M

021　/　2023　/　RWKV　/　**原始設定或模型卡**

相鄰時間步混合後，分別更新帶衰減的加權分子與分母，通道混合處理特徵。

## 官方論文與程式

- **論文／技術報告**　[RWKV: Reinventing RNNs for the Transformer Era](https://arxiv.org/abs/2305.13048)
- **模型實作**　[BlinkDL · RWKV-v4 / src/model.py](https://github.com/BlinkDL/RWKV-LM/blob/main/RWKV-v4/src/model.py)
- **轉換／託管權重**　[RWKV/rwkv-4-430m-pile](https://huggingface.co/RWKV/rwkv-4-430m-pile)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/rwkv-4.py)

[![RWKV-4 · 430M · Weighted key-value recurrence](../diagrams/rwkv-4.svg)](../diagrams/rwkv-4.svg)

## 適合與限制

- **優點**　串流時每層只延續有限狀態，歷史變長不必保留逐 token KV。
- **限制**　過往內容已壓縮到狀態，無法像完整注意力一樣查回任意歷史向量。

## 結構與證據

TimeMix | token shift | Squared ReLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 24 |
| 主線寬度 | 1,024 |
| 中間維度 | 4,096 |
| 詞表列數 | 50,277 |
| 位置欄位 | 1,024 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

依序更新帶衰減的分子及分母，展示 WKV 與 token shift。用固定衰減取代完整 time-first 與通道別參數。

```bash
python examples/rwkv-4.py
```

[入口及斷言](../examples/rwkv-4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [RWKV/rwkv-4-430m-pile / config.json](https://huggingface.co/RWKV/rwkv-4-430m-pile/blob/main/config.json)
