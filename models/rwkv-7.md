[← 全部模型](../README.md)　·　[上一篇](llada.md)　·　[下一篇](gemma-3.md)　·　[研究比較](../docs/survey.md)

# RWKV-7 · Goose 0.1B

062　/　2025　/　RWKV　/　**原始設定或模型卡**

用可調衰減、移除舊關聯與寫入新關聯的矩陣狀態取代逐位置的 KV 清單。

## 官方論文與程式

- **論文／技術報告**　[RWKV-7 "Goose" with Expressive Dynamic State Evolution](https://arxiv.org/abs/2503.14456)
- **模型實作**　[RWKV · modeling_rwkv7.py](https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF/blob/main/modeling_rwkv7.py)
- **原廠模型**　[RWKV/RWKV7-Goose-World2.8-0.1B-HF](https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF)
- **官方專案**　[BlinkDL · RWKV-LM / RWKV-v7](https://github.com/BlinkDL/RWKV-LM)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/rwkv-7.py)

[![RWKV-7 · Goose 0.1B · Generalized delta update](../diagrams/rwkv-7.svg)](../diagrams/rwkv-7.svg)

## 適合與限制

- **優點**　可以測試相同鍵反覆覆寫，並保持與歷史長度無關的推論狀態。
- **限制**　同一個有限矩陣承載很多關聯，鍵高度重疊時需要量測遺忘與干擾。

## 結構與證據

Matrix state | token shift | Squared ReLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 12 |
| 主線寬度 | 768 |
| 中間維度 | 3,072 |
| 詞表列數 | 65,536 |
| 位置欄位 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

使用可調衰減的矩陣更新作為示意，省略原式的低秩門、向量修正與完整時間混合。

```bash
python examples/rwkv-7.py
```

[入口及斷言](../examples/rwkv-7.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [RWKV/RWKV7-Goose-World2.8-0.1B-HF / config.json](https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF/blob/main/config.json)
