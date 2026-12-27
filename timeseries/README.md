# 時間序列基礎模型圖鑑

**一條曲線，三種問題。** 遮住末端，考的是預測。遮住中段，模型可以利用左右兩邊補值。把整條線交給模型做分類，還得問它學會的是訊號，還是記住了受試者。

[← 主圖鑑](../README.md)　·　[比較綜述與論文數據](review.md)　·　[論文與程式總表 CSV](index.csv)　·　[合成實驗](experiments.py)　·　[多模態分冊](../multimodal/README.md)

[腦波 9 種方法與校正曲線](../bench/eeg.md)　·　[洩漏與導程壓力測試](../bench/failures.md)　·　[ETT 與 PTB-XL 實測](../bench/README.md)　·　[逐起點與逐標籤結果](../bench/tables.md)　·　[權重及資料版本](../bench/sources.md)

[![遮住一段線，模型在學什麼？八章華語導讀](video/cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/Time-Series-FM-zh-TW.mp4)

**[觀看或下載 2 分 32 秒動畫](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/Time-Series-FM-zh-TW.mp4)**　·　[八章逐字稿與延伸閱讀](video/README.md)　·　[繁中字幕](video/Time-Series-FM-zh-TW.srt)

影片使用 AI 合成台灣華語旁白。01:16 看 EEG 通道換序，01:35 看 ECG 峰距與波形，01:54 看受試者切分。部分合成字音較弱，可對照畫面字幕。

## EEG 研究專題　·　Chi-Sheng Chen

**[從 LCM 到 SPD Token Transformer 的 13 篇作品](eeg.md)**　·　[雙分支架構圖](diagrams/lcm-pretraining.svg)　·　[1 分 35 秒華語動畫](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4)　·　[字幕與逐字稿](video/eeg.md)

用 [LCMv1 公開重作版](models/lcm.md) 追蹤四秒腦波如何產生 352 個詞元，再用 [SPD Token Transformer](models/spdeeg.md) 檢查打亂時間後仍然不變的共變異數。另收錄 [QEEGNet](models/qeegnet.md)、[Mind’s Eye](models/museeeg.md)、[NECOMIMI](models/necomimi.md) 與 [CTNet + GRN](models/ctgrn.md) 等公開工作。

## 從哪一篇讀起

| 你手上的資料 | 第一篇 | 接著看 | 實驗重點 |
|---|---|---|---|
| 長歷史、單一目標 | [PatchTST](models/patchtst.md) | [TimesFM](models/timesfm.md)、[Chronos-Bolt](models/bolt.md) | 切段省下多少運算？如何評估預測區間？ |
| 未來假日已知，實績未知 | [t₀](models/t0.md) | [Chronos-2](models/chronos2.md)、[TimesFM 3.0](models/timesfm3.md) | 欄位發布時間、跨變量遮罩與群組邊界 |
| EEG 動作想像，換人或換帽 | [CBraMod](models/cbramod.md) | [REVE](models/reve.md)、[BrainOmni2](models/brainomni2.md)、[LEAF](models/leaf.md) | 通道幾何、校正成本與跨資料集泛化 |
| 多導程 ECG 或心電圖紙本 | [ST-MEM](models/stmem.md) | [HeartLang](models/heartlang.md)、[HeartBEiT](models/heartbeit.md) | 同樣的心跳間隔可能對應不同形狀 |
| 睡眠、穿戴裝置及缺少模態 | [BIOT](models/biot.md) | [SleepFM](models/sleepfm.md)、[PanLUNA](models/panluna.md) | 對齊時間，分辨訊號缺失與零值 |

## 在 CPU 上重跑

在 repo 根目錄使用 Python 3.10 以上的標準函式庫。無需金鑰、網路、受試者資料或下載權重。

```bash
python timeseries/demo.py --list
python timeseries/demo.py chronos3
python timeseries/demo.py lcm
python timeseries/demo.py spdeeg
python timeseries/demo.py brainomni2
python timeseries/demo.py heartlang
python timeseries/demo.py all
python timeseries/experiments.py
python timeseries/build.py --check
python -m unittest discover -s tests -p 'test_timeseries.py'
```

每篇收錄一個獨立 Python 函式、輸出範例和一個提議的後續實驗。[69 個範例輸出](synthetic.jsonl) 只驗證機制、形狀或反例。[四組對照數據](controls.json) 來自合成資料。[LCMv1 上游測試](lcm_run.json) 另外執行作者的 PyTorch 程式，使用隨機初始化。若要跑預訓練模型，請從各篇開頭查閱作者提供的資源，依該版本的權重條款、通道順序及預處理說明執行。

## 收錄與判讀

截至 2026-12-27，共 69 篇。通用時間序列 27 篇、EEG 主表 13 篇、EEG 延伸 12 篇、ECG 12 篇、光學脈波與跨訊號等 5 篇。作者專題中的 LCM 已計入主表。收錄單位是有獨立設計問題的版本或方法。部分方法也在多模態分冊出現，這裡聚焦時間與感測器。兩冊篇數不宜相加當作獨立底座數量。

- 優先收錄跨任務或跨資料集遷移的預訓練模型，以及有明確介面的通用預測器。作者專題也收錄專項、應用與方法對照，不計作額外基礎模型。另列 TS2Vec、PatchTST、BENDR、CLOCS 等前導工作與 ECG-NAT 等專項對照。年份採本篇所討論的公開版本或發表年，部分預印本另有更早版本。
- 圖從下往上讀。一般圖的左側按輸入、表示、主幹、訓練目標或讀出、用途整理，訓練用的教師或損失不一定在推論時執行。右側是機制簡圖與合成波形。圖中的格數、路由數、波幅與顏色只供說明。各版明確規格以原始來源為準。
- 優先連到原始論文和原作者實作。僅有模型卡、專案頁或使用範例時，按實際資源標示。例如 BrainOmni2 的連結目前只查到專案頁，MIND-EEG 與 TimeH2O 連到模型卡和用法。下載條件依各來源而異。
- 同一研究可同時屬於多個領域，表格採主要比較問題分組。這是選讀綜述，沒有用不同資料切分下的成績排總榜。生理訊號示例只用於方法研究。

## 篇目

[表示與切段](#features)　·　[單序列與機率預測](#forecast)　·　[多變量與條件預測](#multi)　·　[腦波](#eeg)　·　[EEG 延伸](#eegwork)　·　[心電](#ecg)　·　[跨訊號與睡眠](#bio)

<a id="features"></a>

### 表示學習與切段　·　4 篇

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2021 | [TS2Vec](models/ts2vec.md) | 重疊視窗怎麼配對 | [原始論文](https://arxiv.org/abs/2106.10466) · [作者程式](https://github.com/zhihanyue/ts2vec) | `ts2vec` |
| 2022 | [PatchTST](models/patchtst.md) | 分段能省掉多少計算 | [原始論文](https://arxiv.org/abs/2211.14730) · [作者程式](https://github.com/yuqinie98/PatchTST) | `patchtst` |
| 2024 | [MOMENT](models/moment.md) | 重建誤差代表什麼 | [原始論文](https://arxiv.org/abs/2402.03885) · [作者程式](https://github.com/moment-timeseries-foundation-model/moment) | `moment` |
| 2025 | [Mantis](models/mantis.md) | 合成預訓練能保留什麼 | [原始論文](https://arxiv.org/abs/2502.15637) · [作者程式](https://github.com/vfeofanov/mantis) | `mantis` |

<a id="forecast"></a>

### 單序列、長歷史與機率預測　·　11 篇

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2023 | [Lag-Llama](models/lagllama.md) | 延遲特徵與取樣頻率 | [原始論文／技術報告](https://arxiv.org/abs/2310.08278) · [作者程式](https://github.com/time-series-foundation-models/lag-llama) | `lagllama` |
| 2023 | [TimesFM · original](models/timesfm.md) | 輸入短段、輸出長段 | [原始論文／技術報告](https://arxiv.org/abs/2310.10688) · [系列程式，原版見 v1](https://github.com/google-research/timesfm) | `timesfm` |
| 2024 | [Chronos · T5](models/chronos.md) | 把連續值變成字典索引 | [原始論文／技術報告](https://arxiv.org/abs/2403.07815) · [作者程式](https://github.com/amazon-science/chronos-forecasting) | `chronos` |
| 2024 | [Timer](models/timer.md) | 如何從連續片段學預測 | [原始論文／技術報告](https://arxiv.org/abs/2402.02368) · [作者程式](https://github.com/thuml/Large-Time-Series-Model) | `timer` |
| 2024 | [Tiny Time Mixers](models/ttm.md) | 輕量模型如何區分解析度 | [原始論文](https://arxiv.org/abs/2401.03955) · [作者程式](https://github.com/ibm-granite/granite-tsfm) | `ttm` |
| 2024 | [Chronos-Bolt](models/bolt.md) | 直接輸出多步分位數 | [官方模型卡](https://huggingface.co/amazon/chronos-bolt-base) · [作者程式](https://github.com/amazon-science/chronos-forecasting) | `bolt` |
| 2024 | [Time-MoE](models/timemoe.md) | 總參數和實際啟動量 | [原始論文／技術報告](https://arxiv.org/abs/2409.16040) · [作者程式](https://github.com/Time-MoE/Time-MoE) | `timemoe` |
| 2025 | [TimesFM 2.5 · 200M](models/timesfm25.md) | 從點預測延伸到區間 | [官方模型卡](https://huggingface.co/google/timesfm-2.5-200m-pytorch) · [系列程式](https://github.com/google-research/timesfm) | `timesfm25` |
| 2025 | [Sundial](models/sundial.md) | 讓下一段有多種可能 | [原始論文](https://arxiv.org/abs/2502.00816) · [作者程式](https://github.com/thuml/Sundial) | `sundial` |
| 2025 | [TiRex](models/tirex.md) | 怎麼記住遠端線索 | [原始論文／技術報告](https://arxiv.org/abs/2505.23719) · [作者程式](https://github.com/NX-AI/tirex) | `tirex` |
| 2026 | [Timer-S1](models/timers1.md) | 串行預測與稀疏專家 | [原始論文／技術報告](https://arxiv.org/abs/2603.04791) · [作者模型程式](https://huggingface.co/thuml/Timer-S1/blob/main/modeling_TimerS1.py) | `timers1` |

<a id="multi"></a>

### 多變量、共變量與條件預測　·　12 篇

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2024 | [Moirai](models/moirai.md) | 變量數不同怎麼共用主幹 | [原始論文](https://arxiv.org/abs/2402.02592) · [系列程式](https://github.com/SalesforceAIResearch/uni2ts) | `moirai` |
| 2024 | [Moirai-MoE](models/moiraimoe.md) | 每個片段選擇自己的專家 | [原始論文](https://arxiv.org/abs/2410.10469) · [系列程式](https://github.com/SalesforceAIResearch/uni2ts) | `moiraimoe` |
| 2024 | [Timer-XL](models/timerxl.md) | 展平序列後怎麼防止偷看 | [原始論文](https://arxiv.org/abs/2410.04803) · [作者程式](https://github.com/thuml/Timer-XL) | `timerxl` |
| 2025 | [TabPFN-TS](models/tabpfn.md) | 把日期換成特徵列 | [原始論文](https://arxiv.org/abs/2501.02945) · [作者程式](https://github.com/PriorLabs/tabpfn-time-series) | `tabpfn` |
| 2025 | [Moirai 2.0-R · Small](models/moirai2.md) | 缺值和真實零值 | [官方模型卡](https://huggingface.co/Salesforce/moirai-2.0-R-small) · [系列程式](https://github.com/SalesforceAIResearch/uni2ts) | `moirai2` |
| 2025 | [Toto 1.0](models/toto.md) | 監控資料的尖峰和跨指標關係 | [原始論文／技術報告](https://arxiv.org/abs/2505.14766) · [作者程式](https://github.com/DataDog/toto) | `toto` |
| 2025 | [Chronos-2](models/chronos2.md) | 哪些序列可以互相參考 | [原始論文／技術報告](https://arxiv.org/abs/2510.15821) · [作者程式](https://github.com/amazon-science/chronos-forecasting) | `chronos2` |
| 2026 | [Toto 2.0](models/toto2.md) | 單次解碼和分塊解碼 | [原始論文／技術報告](https://arxiv.org/abs/2605.20119) · [作者程式](https://github.com/DataDog/toto) | `toto2` |
| 2026 | [TimesFM 3.0](models/timesfm3.md) | 原生跨變量注意力 | [官方模型卡](https://huggingface.co/google/timesfm-3.0-pytorch) · [系列程式與使用說明](https://github.com/google-research/timesfm) | `timesfm3` |
| 2026 | [t₀ · alpha / beta](models/t0.md) | 日曆與事後實績 | [原始論文／技術報告](https://arxiv.org/abs/2609.24559) · [作者程式](https://github.com/theforecastingcompany/tfc-t0) | `t0` |
| 2026 | [Chronos-3 · Base](models/chronos3.md) | 分位數如何保持順序 | [官方模型卡](https://huggingface.co/amazon/chronos-3-base) · [作者程式](https://github.com/amazon-science/chronos-forecasting) | `chronos3` |
| 2026 | [TimeH2O · v1](models/timeh2o.md) | 一條歷史如何產生多個訓練起點 | [原始論文／技術報告](https://arxiv.org/abs/2612.13597) · [模型卡與推論套件範例](https://huggingface.co/h2oai/timeh2o-v1) | `timeh2o` |

<a id="eeg"></a>

### EEG 腦波與跨感測器學習　·　13 篇

[LCM 雙分支細圖](diagrams/lcm-pretraining.svg)　·　[作者研究專題](eeg.md)　·　[12 篇 EEG 延伸研究](#eegwork)

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2021 | [BENDR](models/bendr.md) | 遮住特徵後，哪些片段算負例 | [原始論文](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2021.653659/full) · [作者程式](https://github.com/SPOClab-ca/BENDR) | `bendr` |
| 2024 | [LaBraM](models/labram.md) | 頻譜重建如何變成分類問題 | [原始論文](https://arxiv.org/abs/2405.18765) · [作者程式](https://github.com/935963004/LaBraM) | `labram` |
| 2024 | [EEGPT](models/eegpt.md) | 重建原始波形還是預測表示 | [原始論文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4540d267eeec4e5dbd9dae9448f0b739-Abstract-Conference.html) · [作者程式](https://github.com/BINE022/EEGPT) | `eegpt` |
| 2024 | [CBraMod](models/cbramod.md) | 為什麼拆開時間和空間 | [原始論文](https://arxiv.org/abs/2412.07236) · [作者程式](https://github.com/wjq-learning/CBraMod) | `cbramod` |
| 2024 | [NeuroLM](models/neurolm.md) | 同一時間的多個腦波詞元 | [原始論文](https://arxiv.org/abs/2409.00101) · [作者程式](https://github.com/935963004/NeuroLM) | `neurolm` |
| 2025 | [LCM](models/lcm.md) | 不同電極配置怎麼共用編碼器 | [預印本](https://arxiv.org/abs/2502.17464v1) · [作者重作版，尚未重現原始成績](https://github.com/ChiShengChen/LCMv1) | `lcm` |
| 2025 | [BrainOmni](models/brainomni.md) | 電極和磁感測器有何不同 | [原始論文](https://arxiv.org/abs/2505.18185) · [作者程式](https://github.com/OpenTSLab/BrainOmni) | `brainomni` |
| 2025 | [REVE](models/reve.md) | 三個位置座標加一個時間座標 | [原始論文](https://arxiv.org/abs/2510.21585) · [作者程式](https://github.com/elouayas/reve_eeg) | `reve` |
| 2025 | [LUNA](models/luna.md) | 先把可變導程讀成固定寬度 | [原始論文](https://arxiv.org/abs/2510.22257) · [作者共用專案](https://github.com/pulp-bio/BioFoundation) | `luna` |
| 2026 | [LEAF · v3](models/leaf.md) | 同一段腦波如何回答不同問題 | [原始論文](https://arxiv.org/abs/2509.24302v3) · [作者程式](https://github.com/Jiang-Muyun/LEAF) | `leaf` |
| 2026 | [EEG-JEPA](models/eegjepa.md) | 目標是由誰定義的 | [原始論文](https://arxiv.org/abs/2608.00114) · [作者程式](https://github.com/SWF-hao/EEG-JEPA-official) | `eegjepa` |
| 2026 | [MIND-EEG · Base](models/mindeeg.md) | 座標和秒數如何跨配置 | [原始論文](https://arxiv.org/abs/2612.24072) · [模型卡與特徵擷取範例](https://huggingface.co/OrangeJuicy/mind-eeg) | `mindeeg` |
| 2026 | [BrainOmni2](models/brainomni2.md) | 重排和缺少感測器的差別 | [原始論文](https://arxiv.org/abs/2612.34320) · [官方專案頁，未見實作](https://github.com/OpenTSLab/BrainOmni2) | `brainomni2` |

<a id="ecg"></a>

### ECG 心電訊號與波形　·　12 篇

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2020 | [CLOCS](models/clocs.md) | 正例可以是誰 | [原始論文](https://arxiv.org/abs/2005.13249) · [作者程式](https://github.com/danikiyasseh/CLOCS) | `clocs` |
| 2023 | [HeartBEiT](models/heartbeit.md) | 只有心電圖圖片時怎麼做 | [原始論文](https://www.nature.com/articles/s41746-023-00840-9) · [作者微調與載入程式](https://github.com/akhilvaid/HeartBEiT) | `heartbeit` |
| 2024 | [ST-MEM](models/stmem.md) | 遮住一段或整條導程 | [原始論文](https://arxiv.org/abs/2402.09450) · [作者程式](https://github.com/vuno/ST-MEM) | `stmem` |
| 2024 | [ECG-FM](models/ecgfm.md) | 遮罩和對比能否互補 | [原始論文](https://arxiv.org/abs/2408.05178) · [作者程式](https://github.com/bowang-lab/ecg-fm) | `ecgfm` |
| 2024 | [ECGFounder](models/ecgfounder.md) | 有監督預訓練可以當基礎模型嗎 | [原始論文](https://arxiv.org/abs/2410.04133) · [作者程式](https://github.com/PKUDigitalHealth/ECGFounder) | `ecgfounder` |
| 2024 | [ECG-JEPA](models/ecgjepa.md) | 預測另一片區域的表示 | [原始論文](https://arxiv.org/abs/2410.08559) · [作者程式](https://github.com/sehunfromdaegu/ECG_JEPA) | `ecgjepa` |
| 2024 | [MERL · ECG](models/merl.md) | 報告對波形增加了什麼資訊 | [原始論文](https://arxiv.org/abs/2403.06659) · [作者程式](https://github.com/cheliu-computation/MERL-ICML2024) | `merl` |
| 2025 | [HeartLang](models/heartlang.md) | 一拍是一個詞嗎 | [原始論文](https://arxiv.org/abs/2502.10707) · [作者程式](https://github.com/PKUDigitalHealth/HeartLang) | `heartlang` |
| 2025 | [xECG](models/xecg.md) | 循環表示要怎麼公平比較 | [原始論文](https://arxiv.org/abs/2509.10151) · [模型與基準程式](https://github.com/dlaskalab/bench-xecg) | `xecg` |
| 2025 | [CLEF](models/clef.md) | 負例是否應該一視同仁 | [原始論文](https://arxiv.org/abs/2512.02180) · [作者程式](https://github.com/Nokia-Bell-Labs/ecg-foundation-model) | `clef` |
| 2026 | [HuBERT-ECG · v4](models/hubertecg.md) | 哪些形狀會被分到同一群 | [預印本 v4](https://www.medrxiv.org/content/10.1101/2024.11.14.24317328v4.full) · [作者程式](https://github.com/Edoar-do/HuBERT-ECG) | `hubertecg` |
| 2026 | [ECG-NAT](models/ecgnat.md) | 逐步擴大能看見的區域 | [原始論文](https://arxiv.org/abs/2605.13194) · [作者程式](https://github.com/Mahsagazeran/ECG-NAT) | `ecgnat` |

<a id="bio"></a>

### 跨訊號、光學脈波與睡眠　·　5 篇

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2023 | [BIOT](models/biot.md) | 跨資料集訊號如何排成一句話 | [原始論文](https://arxiv.org/abs/2305.10351) · [作者程式](https://github.com/ycq091044/BIOT) | `biot` |
| 2024 | [PaPaGei-S](models/papagei.md) | 光學脈波和心電有何不同 | [原始論文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7871f51d332c8661cc729539d7987b21-Abstract-Conference.html) · [作者程式](https://github.com/Nokia-Bell-Labs/papagei-foundation-model) | `papagei` |
| 2024 | [SleepFM · ICML](models/sleepfm.md) | 同時記錄怎麼當作監督 | [原始論文](https://arxiv.org/abs/2405.17766) · [作者程式](https://github.com/rthapa84/sleepfm-codebase) | `sleepfm` |
| 2026 | [SleepFM · Clinical](models/clinical.md) | 從五秒訊號走到整夜表示 | [原始論文](https://www.nature.com/articles/s41591-025-04133-4) · [臨床版程式](https://github.com/zou-group/sleepfm-clinical) | `clinical` |
| 2026 | [PanLUNA](models/panluna.md) | 跨感測器時，同名通道夠嗎 | [原始論文](https://arxiv.org/abs/2604.04297) · [作者共用專案](https://github.com/pulp-bio/BioFoundation) | `panluna` |

<a id="eegwork"></a>

### EEG 專題延伸研究與系統　·　12 篇

以下選自 Chi-Sheng Chen 的公開研究，涵蓋專項解碼、量子電路、生成與跨場次評估。基礎模型 LCM 已在 [EEG 主表](#eeg) 收錄。

| 年 | 模型與圖解 | 研究問題 | 原始資料 | Python ID |
|---|---|---|---|---|
| 2021 | [ACTSNet](models/actsnet.md) | 類別中心可以看哪些人 | [臺大碩士論文](https://tdr.lib.ntu.edu.tw/handle/123456789/82206) · [作者架構重作版](https://github.com/ChiShengChen/ACTSNetv1) | `actsnet` |
| 2023 | [Frontal EEG transfer](models/frontal.md) | 換一個收案來源，模型還準嗎 | [Journal of Affective Disorders](https://doi.org/10.1016/j.jad.2023.08.059) · 未查到該篇公開程式 | `frontal` |
| 2024 | [QEEGNet](models/qeegnet.md) | 如何讀出量子層的特徵 | [IEEE SiPS](https://doi.org/10.1109/SiPS62058.2024.00035) · [作者程式](https://github.com/ChiShengChen/QuantumEEGNet) | `qeegnet` |
| 2024 | [Mind’s Eye · MUSE](models/museeeg.md) | 配對之外，樣本之間也要相似嗎 | [預印本](https://arxiv.org/abs/2406.16910) · [作者程式](https://github.com/ChiShengChen/MUSE_EEG) | `museeeg` |
| 2024 | [Psycho Gundam](models/psychogundam.md) | 離線分類離連續控制有多遠 | [預印本](https://arxiv.org/abs/2411.06414) · [作者專案](https://github.com/ChiShengChen/PSYCHO_GUNDAM) | `psychogundam` |
| 2025 | [QEEGNet · transfer](models/qeegcross.md) | 換任務後還有一致的增益嗎 | [Journal of Signal Processing Systems](https://doi.org/10.1007/s11265-025-01979-2) · [原版架構庫，未確認包含四套評估](https://github.com/ChiShengChen/QuantumEEGNet) | `qeegcross` |
| 2025 | [QMCL](models/qmcl.md) | 量子特徵放在哪條分支 | [IEEE ICASSP](https://doi.org/10.1109/ICASSP49660.2025.10889504) · [作者程式](https://github.com/ChiShengChen/QCL) | `qmcl` |
| 2025 | [NECOMIMI](models/necomimi.md) | 為什麼生成前先預測影像表示 | [JMIR Medical Informatics](https://medinform.jmir.org/2025/1/e72027/) · [作者程式](https://github.com/ChiShengChen/EEG_gen_img_NECOMIMI) | `necomimi` |
| 2025 | [EEG2TEXT-CN](models/eegtextcn.md) | 讀中文時，模型靠腦波還是前文 | [預印本 v3](https://arxiv.org/abs/2506.00854v3) · 未查到該篇公開程式 | `eegtextcn` |
| 2026 | [SPD Token Transformer](models/spdeeg.md) | 一個共變異數詞元留下什麼 | [預印本](https://arxiv.org/abs/2601.21521v1) · 未查到該篇公開程式 | `spdeeg` |
| 2026 | [ACTSNet v2](models/actsnet2.md) | 頻帶融合與分類幾何怎麼分開看 | [專案技術文件](https://github.com/ChiShengChen/ACTSNetv2/blob/0f469249aef6877583823954a32420858642945e/README.md) · [作者專案，未確認獨立 v2 論文](https://github.com/ChiShengChen/ACTSNetv2) | `actsnet2` |
| 2026 | [CTNet + GRN](models/ctgrn.md) | 動態增益真的有幫助嗎 | [預印本](https://arxiv.org/abs/2611.39636) · 未確認論文所列封存碼的公開網址 | `ctgrn` |

## 更新方式

修改 [篇目資料](catalog.tsv)、[來源](sources.json)、[首頁導讀](intro.md.in)、[示範函式](demo.py) 或 [圖形程式](draw.py)，執行 `python timeseries/build.py`，再用 `--check` 核對生成檔。綜述與影片筆記獨立編寫。
