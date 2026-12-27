[← 全部模型](../README.md)　·　[上一篇](qwen-36.md)　·　[下一篇](minimax-m3.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V4 Pro

104　/　2026　/　DeepSeek　/　**原始設定或模型卡**

CSA 從壓縮摘要中選擇，HCA 使用更強壓縮，搭配近距滑窗。殘差為四路 mHC，前三層另有雜湊路由。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348)
- **模型實作**　[DeepSeek · V4 Pro inference/model.py](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/inference/model.py)
- **原廠模型**　[deepseek-ai/DeepSeek-V4-Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-v4.py)

[![DeepSeek-V4 Pro · 4-stream mHC · window 128](../diagrams/deepseek-v4.svg)](../diagrams/deepseek-v4.svg)

## 適合與限制

- **優點**　可讓遠距摘要與附近細節同時參與，降低百萬級上下文的歷史讀取。
- **限制**　摘要可能抹去低頻細節，壓縮、路由與多路殘差的效益需要分項驗證。

## 結構與證據

CSA / HCA | compressed RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 61 |
| 主線寬度 | 7,168 |
| Q 頭 | 128 |
| 每頭寬度 | 512 |
| 每專家中間維度 | 3,072 |
| 詞表列數 | 129,280 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 384 |
| 每次選取 | 6 |
| 共享專家 | 1 |
| 局部視窗 | 128 |
| 索引預算 | 1,024 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

把相鄰兩個已完成的 token 平均，從以前的區塊取候選並保留局部原值。僅測壓縮和因果遮罩，省略 HCA、mHC 及可學壓縮器。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-v4.py
```

[入口及斷言](../examples/deepseek-v4.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-V4-Pro / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/config.json)
