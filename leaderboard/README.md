# 公開排行榜　/　Foundation Model Atlas

[回主圖鑑](../README.md) · [互動版 HTML 下載](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/leaderboard/Atlas-Rank.html) · [CSV](scores.csv) · [JSON 與來源摘要](scores.json) · [如何新增、查核與更新](CONTRIBUTING.md)

**2026-12-28**　共 54 組可比較的設定、258 筆成績。每一組各自排名。同一方法能在不同資料、步數或預算下出現多次。

**先看這三組。** [IV-2a 無個人標記](#bnci-zero) → [加入 32 筆標記](#bnci-k32) → [只用本人資料](#bnci-within)。同一測試組，三種可用的訓練資訊。

**另一個會改變排名的條件是算力。** [固定資料量](#byte-end)和[固定估計訓練量](#compute-6nd-375675420672)用不同切分展示。若要比較同一驗證集上的排名，請看[熱圖與同預算實驗](../scaling/tables.md)。

## 讀表方式

- ↓ 越低越好，↑ 越高越好。名次使用未四捨五入的數值，完全同分並列。差異小時請點協定查配對分析。名次不代表統計顯著。
- 來源重疊表示已知預訓練資料來源相同。未排除表示缺乏逐筆比對。不適用表示方法不使用預訓練權重。[證據與限制](../bench/sources.md)。
- 各列附原始彙總檔。未估計個別區間時省略該欄。種子標準差、作者標準誤及配對差不當作單一分數的區間。臨床相關結果僅供研究。
- 本庫測量、解析期望和作者公開評測以來源欄區分。錯配、人工標籤等壓力測試見[失敗案例](../bench/failures.md)及[視角實驗](../alignment/tables.md)。

## 依使用條件選表

**語言**　[WikiText-2 · 32 詞元前文](#wiki-32) · [WikiText-2 · 256 詞元前文](#wiki-256) · [MMLU-Pro · 選項字母](#mmlu-slice)

**圖文**　[CIFAR-10 · 零樣本提示](#cifar-prompt)

**時序**　[ETTh1 · 未來 24 步](#etth1-24) · [ETTh1 · 未來 48 步](#etth1-48) · [ETTh2 · 未來 24 步](#etth2-24) · [ETTh2 · 未來 48 步](#etth2-48) · [ETTm1 · 未來 24 步](#ettm1-24) · [ETTm1 · 未來 48 步](#ettm1-48) · [ETTm2 · 未來 24 步](#ettm2-24) · [ETTm2 · 未來 48 步](#ettm2-48)

**ECG**　[PTB-XL · 五類平均](#ptb-macro) · [PTB-XL · NORM](#ptb-norm) · [PTB-XL · MI](#ptb-mi) · [PTB-XL · STTC](#ptb-sttc) · [PTB-XL · CD](#ptb-cd) · [PTB-XL · HYP](#ptb-hyp)

**EEG**　[IV-2a · 跨人 0](#bnci-zero) · [IV-2a · 校正 1](#bnci-k1) · [IV-2a · 校正 4](#bnci-k4) · [IV-2a · 校正 8](#bnci-k8) · [IV-2a · 校正 16](#bnci-k16) · [IV-2a · 校正 32](#bnci-k32) · [IV-2a · 只用本人訓練](#bnci-within) · [IV-2a · 跨資料集](#bnci-from-other) · [PhysioMI · 跨人 0](#physio-zero) · [PhysioMI · 校正 1](#physio-k1) · [PhysioMI · 校正 4](#physio-k4) · [PhysioMI · 校正 8](#physio-k8) · [PhysioMI · 校正 16](#physio-k16) · [PhysioMI · 校正 30](#physio-k30) · [PhysioMI · 只用本人訓練](#physio-within) · [PhysioMI · 跨資料集](#physio-from-other)

**多視角**　[TinyCLIP · 每類 16 張](#views-image) · [IV-2a · 輸入組合](#views-eeg) · [PTB-XL · 輸入組合](#views-ecg) · [ETTh1 · 輸入組合](#views-etth1) · [ETTh2 · 輸入組合](#views-etth2) · [ETTm1 · 輸入組合](#views-ettm1) · [ETTm2 · 輸入組合](#views-ettm2)

**規模**　[WikiText-2 · 位元組模型](#byte-end) · [6ND · 93.92 GFLOP](#compute-6nd-93918855168) · [6ND · 187.84 GFLOP](#compute-6nd-187837710336) · [6ND · 375.68 GFLOP](#compute-6nd-375675420672) · [因果矩陣 · 96.74 GFLOP](#compute-causal-96737427456) · [因果矩陣 · 193.47 GFLOP](#compute-causal-193474854912) · [因果矩陣 · 386.95 GFLOP](#compute-causal-386949709824)

**官方紀錄**　[LAMBADA · step 1,000](#pythia-1000) · [LAMBADA · step 3,000](#pythia-3000) · [LAMBADA · step 13,000](#pythia-13000) · [LAMBADA · step 33,000](#pythia-33000) · [LAMBADA · step 73,000](#pythia-73000) · [LAMBADA · step 143,000](#pythia-143000)

<a id="wiki-32"></a>

### WikiText-2 · 32 詞元前文

64 個不重疊的續文區塊，每段 64 個詞元，固定 4,096 個目標。未調權重。 [協定與限制](../bench/tables.md) · 4,096 詞元 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 31M | 112.06 | [本庫實測](../bench/results/language.json) | 未排除 |
| 2 | Pythia 14M | 189.84 | [本庫實測](../bench/results/language.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="wiki-256"></a>

### WikiText-2 · 256 詞元前文

64 個不重疊的續文區塊，每段 64 個詞元，固定 4,096 個目標。未調權重。 [協定與限制](../bench/tables.md) · 4,096 詞元 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 31M | 69.13 | [本庫實測](../bench/results/language.json) | 未排除 |
| 2 | Pythia 14M | 115.04 | [本庫實測](../bench/results/language.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="mmlu-slice"></a>

### MMLU-Pro · 選項字母

14 類各 20 題。按原順序比較各選項字母的預測機率。這組小模型低於隨機基準，字母偏好明顯。 [協定與限制](../bench/failures.md) · 280 題 · v1

| 名次 | 方法 | 準確率 ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 均勻隨機期望 | 11.16% | [解析基準](../bench/results/choice.json) | 不適用 |
| 2 | Pythia 14M | 7.86% | [本庫實測](../bench/results/choice.json) | 未排除 |
| 3 | Pythia 31M | 7.14% | [本庫實測](../bench/results/choice.json) | 未排除 |

- 均勻隨機期望　按題目選項數精算，未呼叫模型。

[回到索引](#依使用條件選表)

<a id="cifar-prompt"></a>

### CIFAR-10 · 零樣本提示

固定 TinyCLIP 權重，各類 100 張測試圖。比較文字提示，排除錯配與重複單張圖對照。 [協定與限制](../bench/tables.md) · 1,000 張 · v1

| 名次 | 方法 | Top-1 ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | TinyCLIP · 完整提示 | 72.1% | [本庫實測](../bench/results/vision.json) | 未排除 |
| 2 | TinyCLIP · 類名 | 71.9% | [本庫實測](../bench/results/vision.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="etth1-24"></a>

### ETTh1 · 未來 24 步

OT 單變量，最多 512 歷史點。每步 60 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 120 起點 · v1

95% 環形區塊區間，每塊 7 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | Bolt Mini | 1.1756 | 1.0275–1.3218 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Tiny | 1.1816 | 1.0366–1.3237 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | TTM | 1.1911 | 1.0847–1.2933 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 最後值 | 1.2196 | 1.1020–1.3340 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 前一日 | 1.5267 | 1.3767–1.6801 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="etth1-48"></a>

### ETTh1 · 未來 48 步

OT 單變量，最多 512 歷史點。每步 60 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 60 起點 · v1

95% 環形區塊區間，每塊 4 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | TTM | 1.3436 | 1.2046–1.4860 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Mini | 1.3742 | 1.1874–1.5671 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | Bolt Tiny | 1.3866 | 1.1935–1.5794 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 最後值 | 1.4515 | 1.2618–1.6494 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 前一日 | 1.6755 | 1.4989–1.8552 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="etth2-24"></a>

### ETTh2 · 未來 24 步

OT 單變量，最多 512 歷史點。每步 60 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 120 起點 · v1

95% 環形區塊區間，每塊 7 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | Bolt Mini | 1.9565 | 1.7453–2.1776 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Tiny | 2.0068 | 1.8000–2.2238 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | TTM | 2.5257 | 2.2761–2.7693 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 前一日 | 2.6774 | 2.3650–2.9977 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 最後值 | 3.2710 | 2.8763–3.6622 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="etth2-48"></a>

### ETTh2 · 未來 48 步

OT 單變量，最多 512 歷史點。每步 60 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 60 起點 · v1

95% 環形區塊區間，每塊 4 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | Bolt Mini | 2.4510 | 2.1771–2.7581 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Tiny | 2.4977 | 2.2053–2.8191 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | TTM | 2.8195 | 2.5424–3.0859 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 前一日 | 3.1268 | 2.7392–3.5201 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 最後值 | 3.6536 | 3.1566–4.1430 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="ettm1-24"></a>

### ETTm1 · 未來 24 步

OT 單變量，最多 512 歷史點。每步 15 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 480 起點 · v1

95% 環形區塊區間，每塊 28 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | Bolt Tiny | 0.6614 | 0.6192–0.7027 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Mini | 0.6621 | 0.6180–0.7059 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | TTM | 0.6969 | 0.6570–0.7330 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 最後值 | 0.7013 | 0.6469–0.7562 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 前一日 | 1.5296 | 1.3807–1.6771 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="ettm1-48"></a>

### ETTm1 · 未來 48 步

OT 單變量，最多 512 歷史點。每步 15 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 240 起點 · v1

95% 環形區塊區間，每塊 14 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 最後值 | 0.8803 | 0.8124–0.9494 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 2 | Bolt Mini | 0.8869 | 0.8131–0.9614 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | Bolt Tiny | 0.8943 | 0.8231–0.9653 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | TTM | 0.9019 | 0.8389–0.9618 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 5 | 前一日 | 1.5296 | 1.3815–1.6787 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="ettm2-24"></a>

### ETTm2 · 未來 24 步

OT 單變量，最多 512 歷史點。每步 15 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 480 起點 · v1

95% 環形區塊區間，每塊 28 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | Bolt Mini | 1.1057 | 1.0136–1.2031 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Tiny | 1.1114 | 1.0209–1.2068 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | TTM | 1.4490 | 1.3200–1.5846 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 最後值 | 1.9901 | 1.7044–2.2641 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 前一日 | 2.6767 | 2.3708–2.9968 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="ettm2-48"></a>

### ETTm2 · 未來 48 步

OT 單變量，最多 512 歷史點。每步 15 分鐘，第 17–20 個月，不重疊目標。抽樣假設與相對最後值的配對差見原表。 [協定與限制](../bench/tables.md) · 240 起點 · v1

95% 環形區塊區間，每塊 14 個起點。

| 名次 | 方法 | MAE ↓ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | Bolt Tiny | 1.5724 | 1.4454–1.7082 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 2 | Bolt Mini | 1.5906 | 1.4613–1.7189 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 3 | TTM | 1.7826 | 1.6207–1.9619 | [本庫實測](../bench/results/forecast.json) | 未排除 |
| 4 | 最後值 | 2.2943 | 2.0417–2.5365 | [本庫實測](../bench/results/forecast.json) | 不適用 |
| 5 | 前一日 | 2.6767 | 2.3698–2.9949 | [本庫實測](../bench/results/forecast.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="ptb-macro"></a>

### PTB-XL · 五類平均

每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。原表另附兩種方法的 macro 配對差區間。僅供研究。 [協定與限制](../bench/tables.md) · 120 人 · v1

| 名次 | 方法 | AUROC ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 波形統計 | 0.8189 | [本庫實測](../bench/results/ecg.json) | 不適用 |
| 2 | HuBERT-ECG 凍結 | 0.7535 | [本庫實測](../bench/results/ecg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="ptb-norm"></a>

### PTB-XL · NORM

每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。原表另附兩種方法的 macro 配對差區間。僅供研究。 [協定與限制](../bench/tables.md) · 120 人 · v1

| 名次 | 方法 | AUROC ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 波形統計 | 0.8544 | [本庫實測](../bench/results/ecg.json) | 不適用 |
| 2 | HuBERT-ECG 凍結 | 0.8446 | [本庫實測](../bench/results/ecg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="ptb-mi"></a>

### PTB-XL · MI

每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。原表另附兩種方法的 macro 配對差區間。僅供研究。 [協定與限制](../bench/tables.md) · 120 人 · v1

| 名次 | 方法 | AUROC ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 波形統計 | 0.8167 | [本庫實測](../bench/results/ecg.json) | 不適用 |
| 2 | HuBERT-ECG 凍結 | 0.7409 | [本庫實測](../bench/results/ecg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="ptb-sttc"></a>

### PTB-XL · STTC

每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。原表另附兩種方法的 macro 配對差區間。僅供研究。 [協定與限制](../bench/tables.md) · 120 人 · v1

| 名次 | 方法 | AUROC ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | HuBERT-ECG 凍結 | 0.8038 | [本庫實測](../bench/results/ecg.json) | 未排除 |
| 2 | 波形統計 | 0.7680 | [本庫實測](../bench/results/ecg.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="ptb-cd"></a>

### PTB-XL · CD

每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。原表另附兩種方法的 macro 配對差區間。僅供研究。 [協定與限制](../bench/tables.md) · 120 人 · v1

| 名次 | 方法 | AUROC ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 波形統計 | 0.7865 | [本庫實測](../bench/results/ecg.json) | 不適用 |
| 2 | HuBERT-ECG 凍結 | 0.6398 | [本庫實測](../bench/results/ecg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="ptb-hyp"></a>

### PTB-XL · HYP

每人一筆，240 人訓練、80 人驗證、第十折 120 人測試。100 Hz 子集實驗。原表另附兩種方法的 macro 配對差區間。僅供研究。 [協定與限制](../bench/tables.md) · 120 人 · v1

| 名次 | 方法 | AUROC ↑ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 波形統計 | 0.8692 | [本庫實測](../bench/results/ecg.json) | 不適用 |
| 2 | HuBERT-ECG 凍結 | 0.7384 | [本庫實測](../bench/results/ecg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="bnci-zero"></a>

### IV-2a · 跨人 0

留一受試者，僅以其他人早期資料擬合。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | EEGPT | 43.71% | 34.34%–53.51% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 2 | 頻帶功率 | 42.55% | 33.99%–51.16% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | 雙頻帶 CSP + LDA | 39.62% | 31.71%–48.77% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | CBraMod | 39.31% | 33.14%–45.72% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | 對數共變異數 | 36.73% | 31.06%–42.52% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 6 | TTM R2 | 35.65% | 32.56%–39.08% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 7 | 白化切空間 | 35.57% | 31.02%–40.20% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 8 | 對數歐氏 MDM | 31.87% | 26.62%–37.62% | [本庫實測](../bench/results/eeg.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="bnci-k1"></a>

### IV-2a · 校正 1

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | EEGPT | 43.72% | 35.43%–52.37% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 2 | CBraMod | 38.93% | 33.08%–45.13% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 3 | 對數共變異數 | 38.34% | 32.07%–44.79% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | 頻帶功率 | 36.02% | 30.66%–42.00% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | TTM R2 | 35.17% | 32.18%–38.49% | [本庫實測](../bench/results/eeg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="bnci-k4"></a>

### IV-2a · 校正 4

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | EEGPT | 43.69% | 35.58%–52.08% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 2 | 對數共變異數 | 41.19% | 34.86%–47.79% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | CBraMod | 39.63% | 34.22%–45.27% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 4 | 頻帶功率 | 39.49% | 33.58%–45.74% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | TTM R2 | 34.74% | 31.75%–38.00% | [本庫實測](../bench/results/eeg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="bnci-k8"></a>

### IV-2a · 校正 8

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | EEGPT | 44.70% | 36.24%–53.53% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 2 | 對數共變異數 | 41.82% | 35.16%–48.70% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | 頻帶功率 | 41.78% | 35.39%–48.29% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | CBraMod | 40.23% | 34.46%–46.17% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | TTM R2 | 34.57% | 32.16%–37.17% | [本庫實測](../bench/results/eeg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="bnci-k16"></a>

### IV-2a · 校正 16

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 45.88% | 37.83%–54.03% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 45.69% | 36.64%–54.98% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 3 | 頻帶功率 | 44.29% | 36.53%–52.15% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | CBraMod | 40.42% | 34.47%–46.57% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | TTM R2 | 34.26% | 32.20%–36.41% | [本庫實測](../bench/results/eeg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="bnci-k32"></a>

### IV-2a · 校正 32

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 48.42% | 39.74%–57.15% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 48.38% | 39.40%–57.38% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 3 | 頻帶功率 | 47.09% | 39.03%–55.48% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | CBraMod | 41.46% | 34.98%–48.30% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | TTM R2 | 35.53% | 32.90%–38.41% | [本庫實測](../bench/results/eeg.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="bnci-within"></a>

### IV-2a · 只用本人訓練

只用本人的早期場次或 runs 訓練。4 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 白化切空間 | 68.44% | 60.61%–75.62% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | 雙頻帶 CSP + LDA | 68.25% | 59.61%–75.96% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | 對數共變異數 | 67.67% | 59.49%–75.23% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | 頻帶功率 | 62.35% | 53.78%–70.18% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | EEGNet 小型版 | 56.52% | 46.91%–66.32% | [本庫實測](../bench/results/eegnet.json) | 不適用 |
| 6 | EEGPT | 55.59% | 45.56%–65.66% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 7 | CBraMod | 50.39% | 43.75%–56.71% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 8 | 對數歐氏 MDM | 48.61% | 41.24%–56.17% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 9 | TTM R2 | 37.92% | 34.68%–41.40% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGNet 小型版　隨機初始化。

[回到索引](#依使用條件選表)

<a id="bnci-from-other"></a>

### IV-2a · 跨資料集

從 PhysioMI 遷移。只比較左右手。2 類，保留第二場，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 9 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 頻帶功率 | 70.22% | 61.88%–79.32% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | 雙頻帶 CSP + LDA | 67.36% | 59.57%–76.47% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | 對數共變異數 | 66.05% | 57.64%–75.00% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | 白化切空間 | 65.74% | 58.26%–74.31% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | EEGPT | 65.59% | 57.56%–74.31% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 6 | 對數歐氏 MDM | 63.19% | 56.48%–70.52% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 7 | CBraMod | 62.73% | 57.02%–69.06% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 8 | TTM R2 | 55.40% | 53.09%–58.26% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGPT　訓練端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-zero"></a>

### PhysioMI · 跨人 0

留一受試者，僅以其他人早期資料擬合。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 雙頻帶 CSP + LDA | 64.56% | 59.54%–69.67% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 62.72% | 57.48%–67.94% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 3 | 頻帶功率 | 62.03% | 56.75%–67.13% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | 白化切空間 | 61.69% | 56.92%–66.35% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | 對數共變異數 | 61.66% | 56.97%–66.18% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 6 | CBraMod | 60.60% | 56.22%–64.93% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 7 | TTM R2 | 56.70% | 52.65%–60.49% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 8 | 對數歐氏 MDM | 56.58% | 53.40%–59.96% | [本庫實測](../bench/results/eeg.json) | 不適用 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-k1"></a>

### PhysioMI · 校正 1

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 63.45% | 59.10%–67.71% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 61.57% | 57.40%–65.69% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 3 | CBraMod | 59.82% | 56.55%–63.14% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 4 | TTM R2 | 56.25% | 52.43%–59.92% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | 頻帶功率 | 53.72% | 50.91%–56.56% | [本庫實測](../bench/results/eeg.json) | 不適用 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-k4"></a>

### PhysioMI · 校正 4

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 64.90% | 60.22%–69.62% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 61.24% | 57.23%–65.00% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 3 | CBraMod | 59.58% | 55.96%–63.08% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 4 | 頻帶功率 | 59.00% | 55.14%–63.16% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | TTM R2 | 55.94% | 52.31%–59.50% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-k8"></a>

### PhysioMI · 校正 8

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 66.32% | 60.81%–71.90% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 61.93% | 57.72%–66.03% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 3 | CBraMod | 61.78% | 58.82%–64.73% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 4 | 頻帶功率 | 59.98% | 54.84%–65.17% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | TTM R2 | 54.94% | 51.55%–58.18% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-k16"></a>

### PhysioMI · 校正 16

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 66.26% | 60.41%–72.04% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | EEGPT | 63.93% | 60.02%–67.61% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 3 | 頻帶功率 | 62.78% | 57.74%–68.11% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | CBraMod | 62.03% | 58.44%–65.49% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | TTM R2 | 55.34% | 51.26%–59.44% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-k30"></a>

### PhysioMI · 校正 30

跨人模型加本人早期校正，每人總標記數如標題。先平均三次校正抽樣。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 對數共變異數 | 67.24% | 61.30%–73.19% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | 頻帶功率 | 65.35% | 59.15%–71.37% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | EEGPT | 63.76% | 58.26%–69.03% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 4 | CBraMod | 63.56% | 59.51%–67.63% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 5 | TTM R2 | 53.43% | 48.66%–58.15% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="physio-within"></a>

### PhysioMI · 只用本人訓練

只用本人的早期場次或 runs 訓練。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | 雙頻帶 CSP + LDA | 65.88% | 60.10%–71.88% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 2 | 白化切空間 | 64.96% | 58.82%–71.32% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | 對數共變異數 | 64.87% | 58.62%–71.12% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 4 | 頻帶功率 | 63.73% | 58.48%–68.95% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | 對數歐氏 MDM | 59.96% | 54.44%–65.60% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 6 | EEGPT | 55.69% | 50.98%–60.41% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 7 | CBraMod | 54.74% | 49.78%–59.93% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 8 | EEGNet 小型版 | 54.49% | 50.42%–58.20% | [本庫實測](../bench/results/eegnet.json) | 不適用 |
| 9 | TTM R2 | 49.05% | 44.92%–53.27% | [本庫實測](../bench/results/eeg.json) | 未排除 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。
- EEGNet 小型版　隨機初始化。

[回到索引](#依使用條件選表)

<a id="physio-from-other"></a>

### PhysioMI · 跨資料集

從 IV-2a 遷移。只比較左右手。2 類，保留R12，受試者等權。各欄只列實際測過的設定。 [協定與限制](../bench/eeg.md) · 32 人 · v1

95% 受試者 bootstrap 區間。

| 名次 | 方法 | BA ↑ | 區間 | 證據 | 預訓練交集 |
|---:|---|---:|---:|---|---|
| 1 | EEGPT | 62.58% | 57.67%–67.55% | [本庫實測](../bench/results/eeg.json) | 來源重疊 |
| 2 | 雙頻帶 CSP + LDA | 62.14% | 56.00%–68.58% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 3 | CBraMod | 58.71% | 53.85%–63.76% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 4 | 對數共變異數 | 58.34% | 53.79%–63.45% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 5 | 頻帶功率 | 57.09% | 51.79%–62.42% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 6 | 白化切空間 | 56.47% | 52.18%–61.41% | [本庫實測](../bench/results/eeg.json) | 不適用 |
| 7 | TTM R2 | 55.47% | 51.51%–59.35% | [本庫實測](../bench/results/eeg.json) | 未排除 |
| 8 | 對數歐氏 MDM | 50.11% | 49.67%–50.67% | [本庫實測](../bench/results/eeg.json) | 不適用 |

- EEGPT　目標端 PhysioMI 已列於 EEGPT 預訓練來源。

[回到索引](#依使用條件選表)

<a id="views-image"></a>

### TinyCLIP · 每類 16 張

TinyCLIP，查詢圖片固定。兩法各使用每類 16 張訓練圖，機率倍率固定為 10。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 1000 張 · v1

| 名次 | 方法 | Brier ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 圖片原型 | 0.6645 | [本庫實測](../alignment/results/image.json) | 未排除 |
| 2 | 文字＋圖片原型 | 0.6648 | [本庫實測](../alignment/results/image.json) | 未排除 |


[回到索引](#依使用條件選表)

<a id="views-eeg"></a>

### IV-2a · 輸入組合

同人跨場、雙頻帶功率、邏輯斯迴歸。先對試次再對人平均。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 9 人 · v1

| 名次 | 方法 | Brier ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 兩者合併 | 0.4981 | [本庫實測](../alignment/results/eeg.json) | 不適用 |
| 2 | 13–30 Hz | 0.5662 | [本庫實測](../alignment/results/eeg.json) | 不適用 |
| 3 | 8–13 Hz | 0.5694 | [本庫實測](../alignment/results/eeg.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="views-ecg"></a>

### PTB-XL · 輸入組合

第十折測試，五個標籤分開擬合，對五個 Brier 等權平均。僅供研究。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 120 人 · v1

| 名次 | 方法 | Brier ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | 兩者合併 | 0.1265 | [本庫實測](../alignment/results/ecg.json) | 不適用 |
| 2 | 肢體導程 | 0.1323 | [本庫實測](../alignment/results/ecg.json) | 不適用 |
| 3 | 胸前導程 | 0.1377 | [本庫實測](../alignment/results/ecg.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="views-etth1"></a>

### ETTh1 · 輸入組合

Ridge 固定係數 100。取過去一天預測 OT 未來 24 步，保留最後四個月。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 120 起點 · v1

| 名次 | 方法 | MSE ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | OT | 3.1840 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 2 | 兩者合併 | 6.0420 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 3 | 負載 | 143.9518 | [本庫實測](../alignment/results/ett.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="views-etth2"></a>

### ETTh2 · 輸入組合

Ridge 固定係數 100。取過去一天預測 OT 未來 24 步，保留最後四個月。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 120 起點 · v1

| 名次 | 方法 | MSE ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | OT | 9.5463 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 2 | 兩者合併 | 14.0779 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 3 | 負載 | 85.6328 | [本庫實測](../alignment/results/ett.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="views-ettm1"></a>

### ETTm1 · 輸入組合

Ridge 固定係數 100。取過去一天預測 OT 未來 24 步，保留最後四個月。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 480 起點 · v1

| 名次 | 方法 | MSE ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | OT | 1.1040 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 2 | 兩者合併 | 1.7539 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 3 | 負載 | 275.3566 | [本庫實測](../alignment/results/ett.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="views-ettm2"></a>

### ETTm2 · 輸入組合

Ridge 固定係數 100。取過去一天預測 OT 未來 24 步，保留最後四個月。 錯配與配對差分列於原表。 [協定與限制](../alignment/tables.md) · 480 起點 · v1

| 名次 | 方法 | MSE ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | OT | 2.9866 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 2 | 兩者合併 | 3.3384 | [本庫實測](../alignment/results/ett.json) | 不適用 |
| 3 | 負載 | 123.5799 | [本庫實測](../alignment/results/ett.json) | 不適用 |


[回到索引](#依使用條件選表)

<a id="byte-end"></a>

### WikiText-2 · 位元組模型

本庫二層解碼器。同一批 2,097,152 個訓練目標，測試 65,536 個位元組。四個初始值的平均。此處只比較固定資料量。 [協定與限制](../scaling/README.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=128 | 1.8103 | [本庫實測](../scaling/byte.json) | 不適用 |
| 2 | d=96 | 1.8515 | [本庫實測](../scaling/byte.json) | 不適用 |
| 3 | d=64 | 1.9285 | [本庫實測](../scaling/byte.json) | 不適用 |
| 4 | d=48 | 1.9612 | [本庫實測](../scaling/byte.json) | 不適用 |
| 5 | d=32 | 2.0313 | [本庫實測](../scaling/byte.json) | 不適用 |

- d=128　435,456 參數，種子 SD 0.0155。
- d=96　252,864 參數，種子 SD 0.0153。
- d=64　119,424 參數，種子 SD 0.0106。
- d=48　71,136 參數，種子 SD 0.0179。
- d=32　35,136 參數，種子 SD 0.0094。

[回到索引](#依使用條件選表)

<a id="compute-6nd-93918855168"></a>

### 6ND · 93.92 GFLOP

WikiText-2，相近的估計訓練計算量，與預算差異至多 0.75%。用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。 [協定與限制](../scaling/tables.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=32 | 2.4607 | [本庫實測](../scaling/matched.json) | 不適用 |
| 2 | d=48 | 2.5892 | [本庫實測](../scaling/matched.json) | 不適用 |
| 3 | d=64 | 2.6637 | [本庫實測](../scaling/matched.json) | 不適用 |
| 4 | d=96 | 2.8835 | [本庫實測](../scaling/matched.json) | 不適用 |
| 5 | d=128 | 3.1021 | [本庫實測](../scaling/matched.json) | 不適用 |

- d=32　435 步，估計 93.91 GFLOP，種子 SD 0.0086。
- d=48　215 步，估計 93.97 GFLOP，種子 SD 0.0223。
- d=64　128 步，估計 93.92 GFLOP，種子 SD 0.0219。
- d=96　60 步，估計 93.22 GFLOP，種子 SD 0.0481。
- d=128　35 步，估計 93.64 GFLOP，種子 SD 0.0635。

[回到索引](#依使用條件選表)

<a id="compute-6nd-187837710336"></a>

### 6ND · 187.84 GFLOP

WikiText-2，相近的估計訓練計算量，與預算差異至多 0.30%。用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。 [協定與限制](../scaling/tables.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=32 | 2.2449 | [本庫實測](../scaling/matched.json) | 不適用 |
| 2 | d=48 | 2.4419 | [本庫實測](../scaling/matched.json) | 不適用 |
| 3 | d=64 | 2.5279 | [本庫實測](../scaling/matched.json) | 不適用 |
| 4 | d=96 | 2.6256 | [本庫實測](../scaling/matched.json) | 不適用 |
| 5 | d=128 | 2.7318 | [本庫實測](../scaling/matched.json) | 不適用 |

- d=32　870 步，估計 187.81 GFLOP，種子 SD 0.0352。
- d=48　430 步，估計 187.94 GFLOP，種子 SD 0.0114。
- d=64　256 步，估計 187.84 GFLOP，種子 SD 0.0054。
- d=96　121 步，估計 187.99 GFLOP，種子 SD 0.0184。
- d=128　70 步，估計 187.28 GFLOP，種子 SD 0.0316。

[回到索引](#依使用條件選表)

<a id="compute-6nd-375675420672"></a>

### 6ND · 375.68 GFLOP

WikiText-2，相近的估計訓練計算量，與預算差異至多 0.30%。用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。 [協定與限制](../scaling/tables.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=32 | 2.0511 | [本庫實測](../scaling/matched.json) | 不適用 |
| 2 | d=48 | 2.1877 | [本庫實測](../scaling/matched.json) | 不適用 |
| 3 | d=64 | 2.3644 | [本庫實測](../scaling/matched.json) | 不適用 |
| 4 | d=96 | 2.5025 | [本庫實測](../scaling/matched.json) | 不適用 |
| 5 | d=128 | 2.5745 | [本庫實測](../scaling/matched.json) | 不適用 |

- d=32　1,740 步，估計 375.62 GFLOP，種子 SD 0.0092。
- d=48　860 步，估計 375.87 GFLOP，種子 SD 0.0269。
- d=64　512 步，估計 375.68 GFLOP，種子 SD 0.0230。
- d=96　242 步，估計 375.97 GFLOP，種子 SD 0.0040。
- d=128　140 步，估計 374.56 GFLOP，種子 SD 0.0044。

[回到索引](#依使用條件選表)

<a id="compute-causal-96737427456"></a>

### 因果矩陣 · 96.74 GFLOP

WikiText-2，相近的估計訓練計算量，與預算差異至多 1.20%。用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。 [協定與限制](../scaling/tables.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=32 | 2.4733 | [本庫實測](../scaling/matched.json) | 不適用 |
| 2 | d=48 | 2.5994 | [本庫實測](../scaling/matched.json) | 不適用 |
| 3 | d=64 | 2.6637 | [本庫實測](../scaling/matched.json) | 不適用 |
| 4 | d=96 | 2.8718 | [本庫實測](../scaling/matched.json) | 不適用 |
| 5 | d=128 | 3.0861 | [本庫實測](../scaling/matched.json) | 不適用 |

- d=32　426 步，估計 96.65 GFLOP，種子 SD 0.0039。
- d=48　213 步，估計 96.61 GFLOP，種子 SD 0.0259。
- d=64　128 步，估計 96.74 GFLOP，種子 SD 0.0219。
- d=96　61 步，估計 96.78 GFLOP，種子 SD 0.0471。
- d=128　36 步，估計 97.90 GFLOP，種子 SD 0.0648。

[回到索引](#依使用條件選表)

<a id="compute-causal-193474854912"></a>

### 因果矩陣 · 193.47 GFLOP

WikiText-2，相近的估計訓練計算量，與預算差異至多 0.20%。用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。 [協定與限制](../scaling/tables.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=32 | 2.2581 | [本庫實測](../scaling/matched.json) | 不適用 |
| 2 | d=48 | 2.4458 | [本庫實測](../scaling/matched.json) | 不適用 |
| 3 | d=64 | 2.5279 | [本庫實測](../scaling/matched.json) | 不適用 |
| 4 | d=96 | 2.6277 | [本庫實測](../scaling/matched.json) | 不適用 |
| 5 | d=128 | 2.7246 | [本庫實測](../scaling/matched.json) | 不適用 |

- d=32　853 步，估計 193.53 GFLOP，種子 SD 0.0297。
- d=48　427 步，估計 193.68 GFLOP，種子 SD 0.0152。
- d=64　256 步，估計 193.47 GFLOP，種子 SD 0.0054。
- d=96　122 步，估計 193.57 GFLOP，種子 SD 0.0214。
- d=128　71 步，估計 193.08 GFLOP，種子 SD 0.0298。

[回到索引](#依使用條件選表)

<a id="compute-causal-386949709824"></a>

### 因果矩陣 · 386.95 GFLOP

WikiText-2，相近的估計訓練計算量，與預算差異至多 0.20%。用驗證集，步數與訓練資料量隨尺寸變化。同一批種子，兩種公式分表。成本為估值。 [協定與限制](../scaling/tables.md) · 4 種子 · v1

| 名次 | 方法 | nat/byte ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | d=32 | 2.0580 | [本庫實測](../scaling/matched.json) | 不適用 |
| 2 | d=48 | 2.1867 | [本庫實測](../scaling/matched.json) | 不適用 |
| 3 | d=64 | 2.3644 | [本庫實測](../scaling/matched.json) | 不適用 |
| 4 | d=96 | 2.4996 | [本庫實測](../scaling/matched.json) | 不適用 |
| 5 | d=128 | 2.5782 | [本庫實測](../scaling/matched.json) | 不適用 |

- d=32　1,705 步，估計 386.84 GFLOP，種子 SD 0.0094。
- d=48　853 步，估計 386.90 GFLOP，種子 SD 0.0269。
- d=64　512 步，估計 386.95 GFLOP，種子 SD 0.0230。
- d=96　244 步，估計 387.14 GFLOP，種子 SD 0.0054。
- d=128　142 步，估計 386.17 GFLOP，種子 SD 0.0016。

[回到索引](#依使用條件選表)

<a id="pythia-1000"></a>

### LAMBADA · step 1,000

EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。缺少同設定的 1B 評測。 [協定與限制](../scaling/README.md) · 官方紀錄 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 1.4B | 1683.435 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 2 | Pythia 2.8B | 2553.765 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 3 | Pythia 160M | 2591.451 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 4 | Pythia 12B | 4354.318 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 5 | Pythia 70M | 4465.309 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 6 | Pythia 410M | 4769.766 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 7 | Pythia 6.9B | 5821.820 | [作者評測重算](../scaling/pythia.json) | 未排除 |

- Pythia 1.4B　作者報告的 PPL 標準誤 70.149。
- Pythia 2.8B　作者報告的 PPL 標準誤 110.576。
- Pythia 160M　作者報告的 PPL 標準誤 111.222。
- Pythia 12B　作者報告的 PPL 標準誤 181.907。
- Pythia 70M　作者報告的 PPL 標準誤 200.196。
- Pythia 410M　作者報告的 PPL 標準誤 193.666。
- Pythia 6.9B　作者報告的 PPL 標準誤 231.011。

[回到索引](#依使用條件選表)

<a id="pythia-3000"></a>

### LAMBADA · step 3,000

EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。缺少同設定的 1B 評測。 [協定與限制](../scaling/README.md) · 官方紀錄 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 2.8B | 41.850 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 2 | Pythia 12B | 42.153 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 3 | Pythia 1.4B | 44.178 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 4 | Pythia 6.9B | 45.709 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 5 | Pythia 410M | 87.329 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 6 | Pythia 160M | 135.017 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 7 | Pythia 70M | 411.658 | [作者評測重算](../scaling/pythia.json) | 未排除 |

- Pythia 2.8B　作者報告的 PPL 標準誤 1.530。
- Pythia 12B　作者報告的 PPL 標準誤 1.579。
- Pythia 1.4B　作者報告的 PPL 標準誤 1.717。
- Pythia 6.9B　作者報告的 PPL 標準誤 1.727。
- Pythia 410M　作者報告的 PPL 標準誤 3.663。
- Pythia 160M　作者報告的 PPL 標準誤 5.690。
- Pythia 70M　作者報告的 PPL 標準誤 17.895。

[回到索引](#依使用條件選表)

<a id="pythia-13000"></a>

### LAMBADA · step 13,000

EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。缺少同設定的 1B 評測。 [協定與限制](../scaling/README.md) · 官方紀錄 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 12B | 9.101 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 2 | Pythia 6.9B | 9.857 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 3 | Pythia 2.8B | 10.214 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 4 | Pythia 1.4B | 13.484 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 5 | Pythia 410M | 20.940 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 6 | Pythia 160M | 49.689 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 7 | Pythia 70M | 136.248 | [作者評測重算](../scaling/pythia.json) | 未排除 |

- Pythia 12B　作者報告的 PPL 標準誤 0.253。
- Pythia 6.9B　作者報告的 PPL 標準誤 0.279。
- Pythia 2.8B　作者報告的 PPL 標準誤 0.296。
- Pythia 1.4B　作者報告的 PPL 標準誤 0.412。
- Pythia 410M　作者報告的 PPL 標準誤 0.715。
- Pythia 160M　作者報告的 PPL 標準誤 1.890。
- Pythia 70M　作者報告的 PPL 標準誤 5.841。

[回到索引](#依使用條件選表)

<a id="pythia-33000"></a>

### LAMBADA · step 33,000

EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。缺少同設定的 1B 評測。 [協定與限制](../scaling/README.md) · 官方紀錄 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 12B | 6.134 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 2 | Pythia 6.9B | 6.310 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 3 | Pythia 2.8B | 7.170 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 4 | Pythia 1.4B | 8.994 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 5 | Pythia 410M | 15.787 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 6 | Pythia 160M | 37.072 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 7 | Pythia 70M | 118.096 | [作者評測重算](../scaling/pythia.json) | 未排除 |

- Pythia 12B　作者報告的 PPL 標準誤 0.150。
- Pythia 6.9B　作者報告的 PPL 標準誤 0.157。
- Pythia 2.8B　作者報告的 PPL 標準誤 0.191。
- Pythia 1.4B　作者報告的 PPL 標準誤 0.250。
- Pythia 410M　作者報告的 PPL 標準誤 0.505。
- Pythia 160M　作者報告的 PPL 標準誤 1.359。
- Pythia 70M　作者報告的 PPL 標準誤 4.945。

[回到索引](#依使用條件選表)

<a id="pythia-73000"></a>

### LAMBADA · step 73,000

EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。缺少同設定的 1B 評測。 [協定與限制](../scaling/README.md) · 官方紀錄 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 12B | 4.517 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 2 | Pythia 6.9B | 5.078 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 3 | Pythia 2.8B | 5.586 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 4 | Pythia 1.4B | 6.843 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 5 | Pythia 410M | 13.009 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 6 | Pythia 160M | 28.551 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 7 | Pythia 70M | 117.099 | [作者評測重算](../scaling/pythia.json) | 未排除 |

- Pythia 12B　作者報告的 PPL 標準誤 0.101。
- Pythia 6.9B　作者報告的 PPL 標準誤 0.118。
- Pythia 2.8B　作者報告的 PPL 標準誤 0.137。
- Pythia 1.4B　作者報告的 PPL 標準誤 0.180。
- Pythia 410M　作者報告的 PPL 標準誤 0.399。
- Pythia 160M　作者報告的 PPL 標準誤 1.008。
- Pythia 70M　作者報告的 PPL 標準誤 4.945。

[回到索引](#依使用條件選表)

<a id="pythia-143000"></a>

### LAMBADA · step 143,000

EleutherAI 公開 zero-shot 紀錄。相同評估版本與步數，未重跑權重。缺少同設定的 1B 評測。 [協定與限制](../scaling/README.md) · 官方紀錄 · v1

| 名次 | 方法 | PPL ↓ | 證據 | 預訓練交集 |
|---:|---|---:|---|---|
| 1 | Pythia 12B | 3.924 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 2 | Pythia 6.9B | 4.449 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 3 | Pythia 2.8B | 5.036 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 4 | Pythia 1.4B | 6.086 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 5 | Pythia 410M | 10.828 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 6 | Pythia 160M | 38.065 | [作者評測重算](../scaling/pythia.json) | 未排除 |
| 7 | Pythia 70M | 142.429 | [作者評測重算](../scaling/pythia.json) | 未排除 |

- Pythia 12B　作者報告的 PPL 標準誤 0.084。
- Pythia 6.9B　作者報告的 PPL 標準誤 0.100。
- Pythia 2.8B　作者報告的 PPL 標準誤 0.119。
- Pythia 1.4B　作者報告的 PPL 標準誤 0.155。
- Pythia 410M　作者報告的 PPL 標準誤 0.323。
- Pythia 160M　作者報告的 PPL 標準誤 1.436。
- Pythia 70M　作者報告的 PPL 標準誤 6.044。

[回到索引](#依使用條件選表)
