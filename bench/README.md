# V5–V7　公開權重實測與重跑指南

[回主圖鑑](../README.md) · [依評估條件查排行](../leaderboard/README.md) · [架構與成本](../practice/README.md) · [完整數字與區間](tables.md) · [輸入版本與 SHA-256](manifest.json) · [機器可讀輸出](results/)

**[V6　腦波與跨資料集比較](eeg.md)** · [9 種方法的表格](eeg_tables.md) · **[V7　失敗案例與洩漏](failures.md)** · [權重及資料交集](sources.md)

**先選問題，再看分數。** 這裡把一個決策拆成「固定輸入」「改一個條件」「看哪個結果會改變」。這些是本專案在 CPU 上的子集實驗。各篇論文引用、作者重作、其他團隊評估及本機數字分開閱讀。所有標記、數值與時間都來自指定切分，不能由此替其他尺寸或模型家族排名。

| 想做的決定 | 這次實際觀察到什麼 | 保留哪些證據 |
|---|---|---|
| 多讀前文有幫助嗎？ | Pythia 31M 對同一批後文的 PPL 從 112.06 降到 69.13。錯置長前文後變成 148.51 | [每個區塊的損失](results/language.json) · [Python](language.py) |
| 換提示能否改變個別答案？ | TinyCLIP 兩套提示整體只差 0.2 個百分點，但有 18.7% 圖片改變預測 | [四組混淆矩陣](results/vision.json) · [Python](vision.py) |
| 預測要換成預訓練模型嗎？ | ETTh2 的 48 步 MAE 從最後值 3.654 降到 Bolt Mini 2.451。ETTm1 同樣步數是 0.880 和 0.887 | [40 組結果與逐起點誤差](results/forecast.json) · [Python](forecast.py) |
| ECG 凍結特徵值得用嗎？ | 120 人測試集的 macro AUROC 為 0.7535，波形統計為 0.8189。差值與區間見下方 | [五標籤與驗證閾值](results/ecg.json) · [Python](ecg.py) |
| 新受試者和熟悉的使用者要選同一個方法嗎？ | IV-2a 跨人時 EEGPT 對比對數共變異數為 +6.98 個百分點，用本人前一場訓練則為 −12.08 個百分點 | [腦波結果與校正曲線](eeg.md) |
| 有什麼測試會讓我改變判斷？ | 隨機的個人標籤可得到 98.87%。ECG 增益改變時 AUROC 沒動，機率卻變了。選項換序揭露字母偏好 | [五組反例與重現紀錄](failures.md) |

## 不下載任何資料，先核對報表

從 repo 根目錄執行。這一段只需 Python 3.12 標準函式庫。程式從保存的 JSON 重建 Markdown，包含移動區塊重抽樣與逐類錯誤表。

```bash
python -m bench.tables
python -m unittest discover -s tests -p test_bench.py
```

## 真正載入權重與資料

這組相依套件與圖鑑的縮小版示範分開。先讀[各資料與模型的使用條件](sources.md)，尤其是生理訊號與非商用權重。可按任務下載。下例在 Linux、Python 3.12 使用 CPU，無需 API 金鑰。重新下載不會覆寫與清單摘要不符的檔案。

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.7.1 torchaudio==2.7.1
python -m pip install -r bench/requirements.txt
python -m pip check
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TOKENIZERS_PARALLELISM=false
export ATLAS_DATA="$HOME/.cache/atlas-v7/raw"
export ATLAS_WORK="$HOME/.cache/atlas-v7/work"
python -m bench.fetch language vision forecast ecg
python -m bench.fetch language vision forecast ecg --verify
export HF_HUB_OFFLINE=1
python -m bench.language
python -m bench.choice
python -m bench.serving
python -m bench.vision
python -m bench.forecast
python -m bench.ecg
python -m bench.stress
python -m bench.validation -v
python -m bench.tables "$ATLAS_WORK/results" > "$ATLAS_WORK/tables.md"
```

`fetch` 同時支援單一組別和 `all`。`--verify` 只讀本機。每個模型用固定 revision 的 safetensors，無需執行下載的程式碼。資料、模型與運算快取預設放家目錄，完成後輸出到 `$ATLAS_WORK/results`。不要將原始資料或個案級預測加入版本庫。更換來源、套件或前處理時請指定新的工作目錄。載入失敗時先檢查版本與摘要，避免用最新版替換舊結果。

## 語言　多給 224 個詞元換到什麼？

[模型導讀](../models/pythia.md) · [配對結果](tables.md#語言)

WikiText-2 raw v1 測試集各列用換行串接。採相同 tokenizer，從頭到尾等距取 64 個不重疊的 320 詞元區塊。每次只計算最後 64 個目標詞元，老師強制輸入先前真值。前文取相鄰的 32、完整的 256，或前一區塊的 256，首尾循環。PPL 是所有目標平均負對數概似的指數，與全測試集滑動視窗 PPL 不同。配對差在負對數概似尺度計算，按區塊抽 5,000 次。完整前文收益不代表長文件檢索能力。可交叉檢查 [280 道 MMLU-Pro 題目的選項位置測試](failures.md#option-order)。

## 圖文　分數不動，個案會動

[CLIP 原理](../multimodal/models/clip.md) · [逐類混淆](tables.md#圖文)

取 CIFAR-10 測試集每類原順序前 100 張，使用 TinyCLIP 對應的影像處理器。比較歸一化圖文向量的餘弦相似度。文字只用類名，或固定 `a photo of a {name}`，沒有挑選提示。後者 top-1 為 72.1%，top-3 為 93.8%。前者 top-1 為 71.9%。按圖片配對重抽 5,000 次，差為 +0.2 個百分點，95% 區間 −2.0 至 +2.4。

將圖片依類別分組後循環移動一整類的 100 列，保留原標記，正確率降到 2.0%。這是刻意錯類的檢查，沒有隨機獨立假設。所有輸入都換成同一張則為 10%。誤判有方向性，完整提示下有 37 張汽車被判成卡車，反方向只有 1 張。實務上應保存每類召回率和輸出改變率。

## 時間序列　同樣 48 步，長度不一樣

[Chronos-Bolt](../timeseries/models/bolt.md) · [Tiny Time Mixers](../timeseries/models/ttm.md) · [逐起點配對區間](tables.md#forecast-table)

四條 ETT 序列都只用 OT。每月按 30 天，採前 20 個月中的最後 4 個月測試。每個起點只給過去 512 點，同一預測長度內的目標區間互不重疊。ETTh 每小時取樣，ETTm 每 15 分鐘取樣，48 步各是兩天和半天。合計 1,800 個「序列、長度、起點」組合，兩種長度會重用部分時間點。

- **基線**　最後值固定外推，或重複前一日的 24 或 96 個點。
- **點估計**　TTM R2 用 512 → 96 版本並截取前段。Bolt Tiny、Mini 用第 50 百分位。三者未以這批目標再訓練。未全面排除預訓練資料重疊。
- **誤差**　MAE 與 RMSE 使用原值。MASE 分母是當次 512 點歷史內「相隔一天」的平均絕對差，每個起點先除再平均。其他評測若用整個訓練集當分母，數值不能直接對照。
- **區間**　Bolt 的 80% 區間實際涵蓋率從 69.2% 到 81.8%。三個分位數的 pinball loss 和連續分布 CRPS 是兩個不同量。逐點涵蓋率也無法保證整段路徑同時落在區間內。

以 ETTm1 的 48 步為例，Bolt Mini 比最後值多 0.0067，配對區間為 −0.0381 到 +0.0495。ETTh2 同一欄則少 1.2025，區間為 −1.6202 到 −0.7852。平均名次會隱去基線本身的強弱。

## ECG　先和 84 個波形統計量比較

[HuBERT-ECG 導讀](../timeseries/models/hubertecg.md) · [抽樣](cohort.py) · [逐標籤結果](tables.md#ecg)

PTB-XL 1.0.3 依紀錄編號由小到大取每人第一筆。沿用官方折，1–8、9、10 各組按 2026、2027、2028 打散抽 240、80、120 人，總共 440 人，互不重疊。SCP 診斷碼按是否出現映至 NORM、MI、STTC、CD、HYP，多標籤，不按信心值篩選。保留五類都沒有的紀錄。

1. 核對 12 導程次序、100 Hz、增益及 10 秒長度，轉成 mV。簡單特徵用每導程五個分位數、標準差及一階差分標準差。
2. 凍結 HuBERT-ECG Small。用標準 HubertModel 讀入編碼器參數，排除預訓練投影和標籤嵌入，其他鍵嚴格核對。每筆分兩個 5 秒窗，窗內各導程依序串接成 6,000 點。最後隱層先平均時間再平均兩窗。此轉換沿用資料庫 100 Hz 檔，沒有逐項複製原文前處理或做全模型微調。
3. 各特徵各標籤共用訓練組標準化與 logistic regression，C = 0.1。驗證組以 0.05 間距在 0.05 至 0.95 取 BA 最高的閾值，同分選較低者。測試組只用來評估。AUROC 和 AP 直接使用機率。
4. 對相同測試者重抽 2,000 次，每次重算五類 AUROC 再平均。凍結特徵減波形統計為 −0.0655，95% 區間 −0.1259 至 −0.0074。這只反映固定模型在這批測試者的抽樣變動。沒有重抽訓練組，無法涵蓋跨醫院變化。

**使用限制**　僅供研究與教學。單一資料庫、有限標記、固定輸入轉換和分類頭均影響差值。正式用途還要獨立外部驗證、校準與臨床評估。

## 計時邊界

使用共享 AMD EPYC 9V74 主機上的 x86-64 CPU，模型以 FP32 執行。WikiText、圖文、預測及主要 ECG 實驗各設兩個 PyTorch 執行緒。預處理與統計可能使用雙精度。批次 1，一次暖機，20 次測量。預填只量模型到最後一個 logits，未含分詞、傳輸與排隊。解碼從已建立的 KV 開始，取 16 次貪婪解碼的每步平均再報分位數。圖文和 ECG 只量編碼。共享主機有其他工作，p95 易受干擾。[時間表](tables.md#cpu-時間)不能直接代替服務 TTFT、吞吐或顯存測試。

### 單執行緒的首詞延遲和快取核對

[計時程式](serving.py) · [原始量測](results/serving.json) · [成本公式](../practice/training.md)

這一輪等其他推論工作結束後另跑。CPU 使用一個 PyTorch 執行緒，FP32、批次 1。餵入 ID 1 到輸入長度的連續整數。先暖機 3 次，再做 20 次各 16 詞元的固定長度貪婪生成。從張量就緒到得到第一個詞元為本機 TTFT，總時間包含首詞與後續 15 步。吞吐為總輸出數除以總秒數。沒有伺服器、網路、排隊、載入或分詞時間，請勿和上一輪直接比較速度。

| 模型 | 輸入 | TTFT p50 / p95 毫秒 | 生成 16 詞元 p50 毫秒 | 詞元／秒 | 最後 KV 大小 |
|---|---:|---:|---:|---:|---:|
| Pythia 14M | 32 | 12.83 / 16.31 | 182.73 | 87.34 | 282 KiB |
| Pythia 14M | 256 | 41.84 / 71.42 | 252.81 | 60.29 | 1,626 KiB |
| Pythia 31M | 32 | 28.31 / 36.78 | 385.71 | 42.06 | 564 KiB |
| Pythia 31M | 256 | 85.66 / 143.23 | 411.93 | 37.09 | 3,252 KiB |

最後一個新詞元只輸出、尚未再次餵回模型，所以快取長度是 $T+15$。31M 的 256 詞元輸入有 $2\times 6\times 256\times 271\times 4=3{,}330{,}048$ bytes，和逐層 K、V 張量的元素數乘資料寬度加總相等。工作台採容量規劃的 $T+G$ 上界，會多預留一個位置。使用量另含配置器和中間結果，不能拿 KV 大小當程序峰值記憶體。

## 收錄邊界

本次實際載入九份固定權重。腦波另測小型 EEGNet、五個傳統方法，以及三種凍結編碼器。TTM 同時參與預測和腦波實驗，只算一份。完整數據、失敗對照和重建器都放在本目錄。對照單位是特定任務和預算，沒有把不同模態的分數加成總排名。

尚未執行的項目包括完整 MMLU-Pro、GPQA、HumanEval、RULER、LongBench、MMMU、MathVista、Video-MME、[GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval)、Electricity、OpenBMI、Dreyer、TUAB 與 CPSC2018。EEG 本機比較尚未納入 LaBraM、REVE、MOMENT、Mantis、CTNet、EEG Conformer、ShallowConvNet、DeepConvNet 或已預訓練的 LCM。公開圖解、論文數字與作者重作各自保留，不填入本庫未跑的格子。
