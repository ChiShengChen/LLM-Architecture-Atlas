[← 全部模型](../README.md)　·　[上一篇](gpt-53.md)　·　[下一篇](gpt-55.md)　·　[研究比較](../docs/survey.md)

# GPT-5.4

123　/　2026　/　OpenAI　/　**公開介面／訓練流程**

畫面觀察後由模型提出下一步，再由受控環境執行。畫面座標和實際點擊結果可分別紀錄。

[![GPT-5.4 · Computer use](../diagrams/gpt-54.svg)](../diagrams/gpt-54.svg)

## 適合與限制

- **優點**　沿用現有圖形介面也可以完成跨應用的資料整理。
- **限制**　縮放、視窗移動或過期畫面都會造成點錯，執行前需要檢查最新狀態。

## 公開行為與證據

Screenshot + goal

公開資料不足以依圖還原網路。圖內只呈現發布當時的系統、介面或訓練資訊，右側為本專案設計的應用測試。

## Python 實驗

把邏輯座標換成裝置座標後核對中心點，不會操作真實設備。

```bash
python examples/gpt-54.py
```

[入口及斷言](../examples/gpt-54.py) · [離線檢查與 API 程式](../atlas/interfaces.py)

預設只用合成範例檢查驗收器能接受正例、拒絕反例。這些資料不是供應商回覆。

## 查核來源

1. [openai.com · introducing gpt 5 4](https://openai.com/index/introducing-gpt-5-4/)
