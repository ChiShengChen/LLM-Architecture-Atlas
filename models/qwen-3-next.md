[← 全部模型](../README.md)　·　[上一篇](seed-oss.md)　·　[下一篇](qwen-3-vl.md)　·　[研究比較](../docs/survey.md)

# Qwen3-Next · 80B-A3B

076　/　2025　/　Alibaba　/　**原始設定或模型卡**

每四層有三層用門控差分更新矩陣狀態，第四層用全注意力。512 個專家中每步選 10 個。

## 官方論文與程式

- **技術文章**　[Qwen3-Next: Towards Ultimate Training & Inference Efficiency](https://qwen.ai/blog?id=qwen3-next)
- **官方專案**　[QwenLM · Next、3.5、3.6 系列共用專案](https://github.com/QwenLM/Qwen3.8)
- **原廠模型**　[Qwen/Qwen3-Next-80B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/qwen-3-next.py)

[![Qwen3-Next · 80B-A3B · 3 recurrent then 1 full](../diagrams/qwen-3-next.svg)](../diagrams/qwen-3-next.svg)

## 適合與限制

- **優點**　減少保留完整歷史的層數，仍提供週期性直接查詢。
- **限制**　狀態掃描與完整 KV 的更新規則不同，分歧解碼或回滾時兩者都要復原。

## 結構與證據

Gated DeltaNet / GQA | state + RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 48 |
| 主線寬度 | 2,048 |
| 注意力分支 Q 頭 | 16 |
| 注意力分支 KV 頭 | 2 |
| 注意力分支 每頭寬度 | 256 |
| 每專家中間維度 | 512 |
| 詞表列數 | 151,936 |
| 位置欄位 | 262,144 |
| 候選專家 | 512 |
| 每次選取 | 10 |
| 共享專家 | 1 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

計算三次門控差分矩陣狀態更新路徑，再接一層顯式注意力。未實作業界的分塊掃描核心。 保留 top-10，候選專家池縮到 20 個，使用簡化 softmax 路由。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 1,048,576 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/qwen-3-next.py
```

[入口及斷言](../examples/qwen-3-next.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [Qwen/Qwen3-Next-80B-A3B-Instruct / config.json](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct/blob/main/config.json)
