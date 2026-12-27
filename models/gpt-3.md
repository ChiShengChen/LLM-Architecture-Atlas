[← 全部模型](../README.md)　·　[上一篇](bart.md)　·　[下一篇](switch.md)　·　[研究比較](../docs/survey.md)

# GPT-3 · 175B

010　/　2020　/　OpenAI　/　**論文或局部披露**

論文表 2.1 指定 96 層與 96 頭。稠密和局部帶狀注意力交替，未假定局部帶寬。

## 官方論文與程式

- **論文／技術報告**　[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)
- **Python SDK**　[OpenAI · openai-python](https://github.com/openai/openai-python)
- **實驗材料**　[OpenAI · GPT-3 評測資料及語料統計](https://github.com/openai/gpt-3)

原廠專案附研究資料與統計。SDK 僅示範用戶端，175B 模型本體未附。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-3.py)

[![GPT-3 · 175B · Dense and local layers](../diagrams/gpt-3.svg)](../diagrams/gpt-3.svg)

## 適合與限制

- **優點**　局部層限制注意範圍，稠密層仍能直接讀到遠處的示範答案。
- **限制**　2,048 個位置要同時分配給示範、問題和答案。原始權重不可供本地驗算。

## 結構與證據

Alternating MHA | learned | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 96 |
| 主線寬度 | 12,288 |
| Q 頭 | 96 |
| KV 頭 | 96 |
| 每頭寬度 | 128 |
| 中間維度 | 49,152 |
| 公告上下文或輸入量級 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先正規化再進入因果注意力與前饋分支。以末端擾動驗證沒有未來資訊洩漏。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 25,165,824 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gpt-3.py
```

[入口及斷言](../examples/gpt-3.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。
