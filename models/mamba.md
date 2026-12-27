[← 全部模型](../README.md)　·　[上一篇](mixtral.md)　·　[下一篇](gpt-4.md)　·　[研究比較](../docs/survey.md)

# Mamba · 2.8B

030　/　2023　/　State Spaces　/　**原始設定或模型卡**

擴張投影與因果卷積後，輸入決定更新與讀出參數。選擇性掃描和門控合在同一殘差子層。

## 官方論文與程式

- **論文／技術報告**　[Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- **模型實作**　[state-spaces · mamba_simple.py](https://github.com/state-spaces/mamba/blob/main/mamba_ssm/modules/mamba_simple.py)
- **原廠模型**　[state-spaces/mamba-2.8b](https://huggingface.co/state-spaces/mamba-2.8b)

[全部模型的官方連結](../docs/official.md) · [本圖鑑的 Python 示範](../examples/mamba.py)

[![Mamba · 2.8B · Input-dependent state update](../diagrams/mamba.svg)](../diagrams/mamba.svg)

## 適合與限制

- **優點**　逐步生成只延續固定大小的狀態，序列掃描的工作量隨長度線性增加。
- **限制**　狀態容量固定，精確複製很久以前的資料需要另做壓力測試。

## 結構與證據

Selective SSM | causal conv | SiLU gate

| 欄位 | 數值 |
|---|---:|
| 層數 | 64 |
| 主線寬度 | 2,560 |
| 中間維度 | 5,120 |
| 詞表列數 | 50,280 |

圖為代表性資料流，混合層與多模態模型的數字以語言主幹為主。位置欄位與實測可用長度要分開看。詳見[規格口徑](../docs/method.md)。

## Python 實驗

比較局部卷積與後續狀態傳遞。第一代只保留小型選擇掃描，第二代展開單頭 SSD 下三角矩陣，沒有硬體優化。

```bash
python examples/mamba.py
```

[入口及斷言](../examples/mamba.py) · [小型主幹](../atlas/network.py) · [注意力、遞迴與專家實作](../atlas/layers.py)

使用隨機權重與縮小後的尺寸，執行一個代表週期。數值僅供檢查運算流程，不衡量原模型能力。

## 其他查核來源

1. [state-spaces/mamba-2.8b-hf / config.json](https://huggingface.co/state-spaces/mamba-2.8b-hf/blob/main/config.json)
