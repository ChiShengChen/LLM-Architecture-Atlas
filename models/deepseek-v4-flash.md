[← 全部模型](../README.md)　·　[上一篇](glm-5.md)　·　[下一篇](gpt-53-codex.md)　·　[研究比較](../docs/survey.md)

# DeepSeek-V4 Flash

120　/　2026　/　DeepSeek　/　**原始設定或模型卡**

與 V4 Pro 保留相同類型的壓縮注意力，主幹縮為 43 層，候選位置上限 512，專家庫縮到 256 個。

## 官方論文與程式

- **論文／技術報告**　[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348)
- **模型實作**　[DeepSeek · V4 Flash inference/model.py](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash/blob/main/inference/model.py)
- **原廠模型**　[deepseek-ai/DeepSeek-V4-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/deepseek-v4-flash.py)

[![DeepSeek-V4 Flash · 43 blocks · 512 candidates](../diagrams/deepseek-v4-flash.svg)](../diagrams/deepseek-v4-flash.svg)

## 適合與限制

- **優點**　能在較小的主幹和索引預算下觀察壓縮注意力與局部視窗的配合。
- **限制**　較窄的候選集合可能排除更多遠距細節，必須分開測量索引召回和生成正確率。

## 結構與證據

CSA / HCA | compressed RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 43 |
| 主線寬度 | 4,096 |
| Q 頭 | 64 |
| 每頭寬度 | 512 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 129,280 |
| 位置欄位 | 1,048,576 |
| 候選專家 | 256 |
| 每次選取 | 6 |
| 共享專家 | 1 |
| 局部視窗 | 128 |
| 索引預算 | 512 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

把相鄰兩個已完成的 token 平均，從以前的區塊取候選並保留局部原值。僅測壓縮和因果遮罩，省略 HCA、mHC 及可學壓縮器。 保留 top-6，候選專家池縮到 12 個，使用簡化 softmax 路由。

```bash
python examples/deepseek-v4-flash.py
```

[入口及斷言](../examples/deepseek-v4-flash.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [deepseek-ai/DeepSeek-V4-Flash / config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash/blob/main/config.json)
