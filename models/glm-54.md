[← 全部模型](../README.md)　·　[上一篇](muse-spark-open.md)　·　[下一篇](kimi-k31.md)　·　[研究比較](../docs/survey.md)

# GLM-5.4

112　/　2026　/　Z.ai　/　**原始設定或模型卡**

原廠文字設定有 78 個獨立層。先走 26 層，中間 28 層共用兩趟，再走 24 層，合計 106 次。第二趟重用稀疏 KV 及索引，另保留局部視窗。

## 官方論文與程式

- **技術文章**　[GLM-5.4 · Toward Generalized Coding with Our First Loop Transformer](https://z.ai/blog/glm-5.4)
- **官方專案**　[Z.ai · GLM-5 家族專案與部署說明](https://github.com/zai-org/GLM-5)
- **原廠模型**　[zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
- **家族論文**　[GLM-5: from Vibe Coding to Agentic Engineering](https://arxiv.org/abs/2602.15763)

原廠設定檔列出前段、共用段與尾段。GLM-5 家族論文只作前代背景。

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/glm-54.py)

[![GLM-5.4 · 78 layers · 106 visits](../diagrams/glm-54.svg)](../diagrams/glm-54.svg)

## 適合與限制

- **優點**　相較第二遍重建整份長快取，可以僅為新一輪附近的內容增配局部 KV。
- **限制**　第二輪遠距選擇受第一輪索引限制，28 乘 2 只涵蓋重複區段，不能當作整網深度。

## 結構與證據

DSA + MLA | partial RoPE | SwiGLU

| 欄位 | 數值 |
|---|---:|
| 獨立層數 | 78 |
| 主線寬度 | 6,144 |
| Q 頭 | 64 |
| 每專家中間維度 | 2,048 |
| 詞表列數 | 154,880 |
| 位置欄位 | 1,048,576 |
| 執行趟數 | 2 |
| 候選專家 | 256 |
| 每次選取 | 8 |
| 共享專家 | 1 |
| 稠密前綴層數 | 3 |
| 局部視窗 | 128 |
| KV 潛在維度 | 512 |
| 索引預算 | 2,048 |
| 前段層數 | 26 |
| 共用區段層數 | 28 |
| 尾段層數 | 24 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

以單一稀疏區塊呼叫兩遍測試權重共享。完整深度由設定計算，縮小版未執行前後段及跨輪 KV 重用。 非文字輸入只用三個合成特徵，不含真實感知塔。 保留 top-8，候選專家池縮到 16 個，使用簡化 softmax 路由。

```bash
python examples/glm-54.py
```

[入口及斷言](../examples/glm-54.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [zai-org/GLM-5.4 / config.json](https://huggingface.co/zai-org/GLM-5.4/blob/main/config.json)
2. [docs.z.ai · glm 5.4](https://docs.z.ai/guides/llm/glm-5.4)
