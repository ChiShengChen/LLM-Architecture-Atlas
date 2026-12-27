[← 全部模型](../README.md)　·　[上一篇](mistral-5-flash.md)　·　[下一篇](deepseek-v4-flash.md)　·　[研究比較](../docs/survey.md)

# GLM-5

119　/　2026　/　Z.ai　/　**原始設定或模型卡**

採用 78 層主線與 2,048 個候選位置，較 4.5 改用壓縮 KV 和稀疏注意力。

## 官方論文與程式

- **論文／技術報告**　[GLM-5: from Vibe Coding to Agentic Engineering](https://arxiv.org/abs/2602.15763)
- **官方專案**　[Z.ai · GLM-5 家族專案與部署說明](https://github.com/zai-org/GLM-5)
- **原廠模型**　[zai-org/GLM-5](https://huggingface.co/zai-org/GLM-5)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/glm-5.py)

[![GLM-5 · Sparse position indexer](../diagrams/glm-5.svg)](../diagrams/glm-5.svg)

## 適合與限制

- **優點**　可以把索引召回與專家選擇分開驗證，定位長文中漏答的環節。
- **限制**　稀疏查詢仍要產生候選及保存索引，短序列的額外開銷可能大於收益。

## 結構與證據

DSA + MLA | partial RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 層數 | 78 |
| 主線寬度 | 6,144 |
| Q 頭 | 64 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 154,880 |
| 位置欄位 | 202,752 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |
| KV 潛在維度 | 512 |
| 索引預算 | 2,048 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

先以小型索引投影選兩個可見位置，再用 MLA 內容分數加權。教學版保留稠密分數矩陣，不能測稀疏加速。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/glm-5.py
```

[入口及斷言](../examples/glm-5.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [zai-org/GLM-5 / config.json](https://huggingface.co/zai-org/GLM-5/blob/main/config.json)
