[← 全部模型](../README.md)　·　[上一篇](switch.md)　·　[下一篇](gpt-neox.md)　·　[研究比較](../docs/survey.md)

# GPT-J · 6B

012　/　2021　/　EleutherAI　/　**原始設定或模型卡**

注意力和 MLP 讀取同一層輸入，頭內只有 64 個通道使用旋轉位置。

## 官方論文與程式

- **模型卡**　[GPT-J 6B · EleutherAI](https://huggingface.co/EleutherAI/gpt-j-6b)
- **模型實作**　[原作者 · mesh-transformer-jax](https://github.com/kingoflolz/mesh-transformer-jax)
- **原廠模型**　[EleutherAI/gpt-j-6b](https://huggingface.co/EleutherAI/gpt-j-6b)

以原作者專案與模型卡為準，未將其他團隊的語料論文列為 GPT-J 論文。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/gpt-j.py)

[![GPT-J · 6B · 64 rotary channels per head](../diagrams/gpt-j.svg)](../diagrams/gpt-j.svg)

## 適合與限制

- **優點**　可讓兩個分支同時開始計算，對研究並行殘差很直觀。
- **限制**　同一層的 MLP 讀不到剛算出的注意力結果，要等下一層才會交互。

## 結構與證據

MHA | partial RoPE | GELU

| 欄位 | 數值 |
|---|---:|
| 層數 | 28 |
| 主線寬度 | 4,096 |
| Q 頭 | 16 |
| KV 頭 | 16 |
| 每頭寬度 | 256 |
| 中間維度 | 16,384 |
| 詞表列數 | 50,400 |
| 位置欄位 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

注意力和前饋分支從同一個主線張量出發，計算後才一起加回。測試只重現資料依賴，沒有模擬兩張 GPU 同步執行。 依圖上的一個標準 KV 分支估算，512 個位置、單批次、FP16 分開保存 K 與 V 時，原尺寸需 8,388,608 bytes。此值未扣視窗或投影共用，並非全網實測。

```bash
python examples/gpt-j.py
```

[入口及斷言](../examples/gpt-j.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [EleutherAI/gpt-j-6b / config.json](https://huggingface.co/EleutherAI/gpt-j-6b/blob/main/config.json)
