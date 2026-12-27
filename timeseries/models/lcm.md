# LCM　·　不同電極配置怎麼共用編碼器

[← EEG 腦波與跨感測器學習](../README.md#eeg)　·　[綜述與證據](../review.md)　·　[上一篇](neurolm.md)　·　[下一篇](brainomni.md)　·　[Chi-Sheng Chen 研究專題](../eeg.md)

**TS 57　/　2025**　·　[EEG 專題影片](../video/eeg.md)　·　[下載 SVG](../diagrams/lcm.svg)

Large Cognition Model 先學通道映射，再將腦波切成片段，交給卷積與 Transformer。LCMv1 公開重作版讓學生看遮罩輸入，教師看完整輸入。用正規化後的表示做均方誤差對齊，並重建遮住的波形。

## 官方論文與程式

- 預印本　[Large Cognition Model: Towards Pretrained EEG Foundation Model](https://arxiv.org/abs/2502.17464v1)
- 作者重作版，尚未重現原始成績　[github.com/ChiShengChen/LCMv1](https://github.com/ChiShengChen/LCMv1)
- Chi-Sheng Chen　第一作者
- 延伸　[本圖與 CPU 檢查採用的程式版本](https://github.com/ChiShengChen/LCMv1/tree/ed9f15b952ebb9b6812db4c0a508387488a760c3/lcm)

[![LCM architecture](../diagrams/lcm.svg)](../diagrams/lcm.svg)

由下往上讀，橙色框標出訓練目標或讀出。右側以示意圖解釋 Momentum teacher。實際層數與訓練、推論流程以原始資料為準。

## 拆開看 LCMv1 的兩條路

[![LCMv1 雙分支預訓練、編碼器與下游分類](../diagrams/lcm-pretraining.svg)](../diagrams/lcm-pretraining.svg)

[五章動畫](../video/eeg.md)　·　[原文圖 1 與表 2](https://arxiv.org/html/2502.17464v1)　·　[設定檔](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/lcm/config.py)　·　[預訓練程式](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/lcm/model/lcm.py)　·　[分類頭](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/lcm/model/classifier.py)

**版本界線**　原始論文由 Chi-Sheng Chen、Ying-Jung Chen、Aidan Hung-Wen Tsai 合著。作者在 [LCMv1 的說明](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/README.md) 指出，原始程式遺失，後來的重作版尚未重現預印本數字。這張細圖與下表描述固定版本的程式，與論文實驗分開。

| 階段 | 單筆張量形狀 | 如何檢查 |
|---|---|---|
| 輸入 | 128 × 1,024 | 這次放入 22 條合成訊號，其餘位置填零。每秒 256 點，共四秒。 |
| 跨配置映射 | 22 × 1,024 | 每個時刻共用一個含偏置的線性映射。它要知道哪個欄位對應哪條訊號。 |
| 分段投影 | 352 × 512 | 每條映射後的通道切成 16 段，每段 64 點。加上通道及時間嵌入後展平。 |
| 學生與教師 | 各 352 × 512 | 264 個位置被替換成遮罩詞元，學生仍計算全部位置。教師讀取完整的詞元。 |
| 重建頭 | 352 × 64 | 僅在被遮住的 264 個位置計算重建均方誤差，目標是映射後的片段。 |
| 四類分類示範 | 353 個位置 → 4 個分數 | 在完整詞元前加 CLS，僅走學生編碼器，分類頭讀第一個位置。 |

令 $z_i$、$h_i$ 分別是學生與教師輸出，$P_i$ 是映射後的片段，$M$ 是遮罩位置集合。重作版預設 $\lambda=1$。下式的均方誤差會對位置和特徵兩個維度取平均。

$$L_A=\mathrm{MSE}(\mathrm{LN}(z),\mathrm{LN}(h)), \qquad L_R=\mathrm{MSE}(\hat P_M,P_M), \qquad L=L_A+\lambda L_R.$$

作者使用對比學習的詞彙。讀這個版本的程式時，實際對齊項是正規化後逐位置的均方誤差，沒有批次負例或 InfoNCE 分母。教師編碼器參數用 $\xi\leftarrow m\xi+(1-m)\theta$ 更新。$m$ 從 0.996 逐漸上升到 1。通道映射與分段投影由兩條路共用。

### 用作者公開實作核對一次

在 repo 根目錄，使用已安裝 PyTorch 的環境。以下步驟將作者庫放到新的本機資料夾。檢查器讀取九個 Python 檔的[內容摘要](../lcm_sources.json)，執行合成輸入的前向、反向、一次 SGD 步驟、一次教師更新與分類頭測試。沒有下載 EEG 資料或權重。

```bash
git clone https://github.com/ChiShengChen/LCMv1.git ../LCMv1-atlas
git -C ../LCMv1-atlas checkout --detach ed9f15b952ebb9b6812db4c0a508387488a760c3
python timeseries/lcm_check.py ../LCMv1-atlas
```

[檢查器](../lcm_check.py)　·　[本次 CPU 原始輸出](../lcm_run.json)

PyTorch 2.7.1 CPU、種子 17、批次 1。可訓練參數 33,976,406，另有凍結的教師參數 33,624,832。以隨機初始化跑一次，表示誤差 1.218417、重建誤差 0.128618、合計 1.3470351。檢查器獨立重算兩個誤差，驗證教師沒有梯度、學生首個卷積層有非零梯度，並核對該層教師更新公式。數值可能隨 PyTorch 版本和硬體變動。這些誤差不能用來估計分類準確率。

### 原始預印本報告了什麼？

[表 2](https://arxiv.org/html/2502.17464v1) 的平衡準確率如下。差距取同一模型在有無預訓練之間的絕對百分點差。

| 資料集 | LCM 未預訓練 | LCM 有預訓練 | 差距 |
|---|---:|---:|---:|
| BCIC-2A | 52.63% | 61.66% | +9.03 個百分點 |
| BCIC-2B | 68.25% | 75.23% | +6.98 個百分點 |

另有一項資料口徑需釐清。原文表 1 在這兩組各列 10 人，公開重作版的設定檔各列 9 人。要比較結果，需從實際納入的受試者、場次和每折分配開始對帳。本文沒有據此推斷差異原因，也沒有將兩筆差距解讀為獨立重現。

可並讀 [EEGPT](eegpt.md) 的表示對齊、[BrainOmni2](brainomni2.md) 的位置查詢與 [CTNet + GRN](ctgrn.md) 的等參數對照。

## 架構取捨

| 觀察面向 | 解讀 |
|---|---|
| 優點 | 同一批資料就能比較高層表示對齊與局部波形重建。通道映射讓不同數量的輸入進入相同寬度的編碼器。 |
| 限制 | 線性映射的每一欄綁定輸入順序，缺少電極、換序和換參考都可能改變特徵。作者註明公開重作版尚未重現預印本成績。 |
| 建議驗證 | 固定同一批人、切分、通道表與訓練預算，比較無預訓練、只對齊、只重建、兩者同用，再做缺導程與換序測試。 |

## Python 最小實驗

依 LCMv1 預設值切段。用單列映射檢查換序時，輸入欄位與權重需一起換。

```bash
python timeseries/demo.py lcm
```

[定位到實作](../demo.py#L418)　·　[四組跨架構對照](../experiments.py)

```json
{
  "tokens": 352,
  "masked": 264,
  "visible": 88,
  "signal": 4.0,
  "wrong_order": 4.5,
  "remapped": 4.0
}
```

這是合成示範輸出的 `result` 欄位，僅用來檢查一個機制或計算。沒有載入原始權重。上表的建議驗證是後續實驗設計。
