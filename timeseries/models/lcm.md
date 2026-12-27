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

<a id="lcm-reproduction"></a>

### 三組作者重作結果

[公開重作紀錄](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/README.md#actual-reproduction-results) 在 BCIC-2A 四分類使用種子 42、123、456，各以交叉熵微調 100 輪。下列是作者提供的平均與標準差。它們和本頁上方的 CPU 檢查是不同證據。

| 公開重作設定 | 預訓練樣本 | 輪數 | 平衡準確率 | 相對未預訓練 | Cohen κ | 加權 F1 |
|---|---:|---:|---:|---:|---:|---:|
| 未預訓練 | — | — | 32.12 ± 2.20% | — | 0.0949 | 0.3105 |
| v2 | 106,970 | 50 | 36.40 ± 2.49% | +4.28 個百分點 | 0.1520 | 0.3477 |
| v3 | 865,399 | 10 | 34.61 ± 1.04% | +2.49 個百分點 | 0.1281 | 0.3316 |

**這些結果能回答什麼？** 在作者重作的三個種子平均上，兩種預訓練設定都比未預訓練高。v3 比 v2 低 1.79 個百分點，同時改了資料量、來源比例與訓練輪數。按每輪遍歷全部樣本粗估，兩者各為 5,348,500 及 8,653,990 次樣本呈現。單憑輪數看不出有效更新量。缺少各種子的配對分數與完整切分，無法據此判斷差異是否顯著，也無法把 v3 的變化歸因給資料規模。

**61.66% 與 36.40% 相差 25.26 個百分點。** 這個差距混合了版本與流程變動。原文表 1 的預訓練來源含 PhysioMI、TSU、SEED，公開重作使用 TUAB 切片、SPIS resting state 的訓練與驗證資料及 BCIC-2A 訓練段。v2 與 v3 分別用 15、125 個 TUAB 資料塊，遮罩比例 0.75，雙損失權重 λ = 1。使用下游訓練段做自監督學習時，需要記錄每折哪些人及場次可見。僅憑同一資料集名稱不能判定有測試洩漏。

| 核對項目 | [競賽 IV-2a](https://www.bbci.de/competition/iv/desc_2a.pdf) | [競賽 IV-2b](https://www.bbci.de/competition/iv/desc_2b.pdf) |
|---|---|---|
| 官方人數與場次 | 9 人，2 個場次 | 9 人，5 個場次 |
| EEG | 22 個通道 | 3 個雙極通道 |
| 分類 | 左手、右手、雙腳、舌頭 | 左手、右手 |
| 原文表 1 所列人數 | 10 | 10 |
| 此版可核對的三種子重作 | 有 | 此紀錄沒有提供 |

要縮小差距，可以先匯出每折人數、訓練與測試場次、事件零點、通道順序、單位與拒收規則。接著固定完整訓練步數及分類頭，分開替換預訓練來源、通道投影與損失。最後才比較預訓練是否改善同一批人的結果。圖鑑未用隨機初始化代替 LCM 的預訓練權重，也未把這三列併入其他模型的本地排名。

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
