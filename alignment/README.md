# V8　多一組輸入，預測真的會更好嗎？

[主圖鑑](../README.md) · [跨架構導讀](../practice/architecture.md) · [配對結果](tables.md) · [實驗程式](study.py) · [數學反例](oracle.py)

準備做一個可穿戴裝置時，要不要再接一組感測器？第一個問題是額外訊號能提供什麼，第二個是現有模型能否把它用好。兩者可以用相同的測試樣本分開檢驗。

[![兩路訊息各自讀出，再比較正確與錯配的融合輸出](flow.svg)](flow.svg)

**先看 IV-2a。** 同一個人的第一場訓練、第二場測試。只用 8–13 Hz 頻帶的準確率是 52.20%，只用 13–30 Hz 是 54.82%，兩者合併為 61.84%。測試時把第二個頻帶循環錯開一個試次，下降至 43.17%。前一項比較回答「值得加嗎」，後一項回答「系統對錯配多敏感」。九位受試者的結果不能推論到全新族群。

## 從架構到可驗證的假設

令 $A$ 為原有觀測，$B$ 為額外觀測，$Y$ 為目標。流程都是先定義可見範圍，再編碼、交換訊息、讀出。$Z_A=e_A(A)$、$Z_B=e_B(B)$，預測為 $h(F(Z_A,Z_B,M))$，其中 $M$ 指出可見的位置。**兩組觀測可以是不同模態、同一模態的兩個視角，或訓練時才可見的教師目標。** 最後一種不能放進部署輸入。

| 架構與原始來源 | 哪些資訊可交換 | 代價或可推翻的預測 |
|---|---|---|
| [GPT](../models/gpt-1.md) 與 [Chronos](../timeseries/models/chronos.md) | 用已知前文或數值歷史預測後續離散單位 | 數值量化會合併不同振幅。保持欲預測的位置不變，用錯置歷史檢查依賴 |
| [CLIP](../multimodal/models/clip.md) 與 [TinyCLIP](https://arxiv.org/abs/2309.12314) | 兩邊各自編碼，用正規化向量內積檢索，可快取文字 | 保持圖片不動、替換類別原型，測量模型依賴哪組參考。全域分數不保證局部定位 |
| [Whisper](../multimodal/models/whisper.md) 與 [LLaVA](../multimodal/models/llava15.md) | 解碼器藉跨注意力或投影後的視覺詞元讀入另一種資料 | 交叉注意力每層有約 $O(n_A n_B d)$ 的配對成本。固定問題替換音訊或圖片，檢驗語言先驗 |
| [I-JEPA](https://arxiv.org/abs/2301.08243)、[ECG-JEPA](../timeseries/models/ecgjepa.md)、[LCM 重作版](../timeseries/models/lcm.md) | 從可見區域預測目標表示。LCMv1 另做波形重建 | 教師可看更多區域，部署時拿掉教師。需檢查遮罩前後是否洩漏鄰近特徵、表示是否坍縮 |
| [EEG2TEXT-CN](../timeseries/models/eegtextcn.md) | 前文和腦波同時協助解碼 | 固定前文後在同一人、同一段落內錯配腦波。另報真實前文和自由生成，按人及段落隔離重複文本 |

[CLIP 作者程式](https://github.com/openai/CLIP) · [TinyCLIP](https://github.com/microsoft/Cream/tree/main/TinyCLIP) · [I-JEPA](https://github.com/facebookresearch/ijepa) · [ECG-JEPA](https://github.com/sehunfromdaegu/ECG_JEPA) · [LCMv1](https://github.com/ChiShengChen/LCMv1) · [EEG2TEXT-CN 論文](https://arxiv.org/abs/2506.00854v3)。最後兩項為本圖鑑作者參與的研究，列為設計對照。本輪未以其權重參賽。

## 一個分析框架，兩個不能混用的量

在同一目標分布上，以 $R(f)=\mathbb E[\ell(Y,f)]$ 表示風險。先假設能使用所有可測預測器，並且損失期望存在。加入 $B$ 後至少可以忽略它，因此最佳風險不會升高。不同損失對這個差值有不同解釋。

**離散目標的對數損失。** 給定 $X$，預測分布 $q$ 的風險是條件熵加上真分布到 $q$ 的平均 KL 散度。取最小值時 KL 為零。因此

$$
R^*(A)-R^*(A,B)=H(Y\mid A)-H(Y\mid A,B)=I(Y;B\mid A).
$$

**平方損失及多類 Brier。** 若 $Y$ 為平方可積向量，設 $m_X=\mathbb E[Y\mid X]$。把 $Y-m_A$ 拆成 $Y-m_{AB}$ 和 $m_{AB}-m_A$。前者在給定 $A,B$ 後條件期望為零，故交叉項消失。

$$
R^*(A)-R^*(A,B)=\mathbb E\left[\lVert m_{AB}-m_A\rVert^2\right].
$$

多類 Brier 取 $Y$ 為 one-hot。多標籤機率與多步回歸在本實驗按輸出維度平均，等式兩側也各除以維數。連續值若只改變條件變異數，均方誤差的最佳解可能完全不動。

**實作端。** 對實際訓練好的模型，令 $e_X=R(f_X)-R^*(X)$。相減得到

$$
G_A=R(f_A)-R(f_{AB})=\underbrace{R^*(A)-R^*(A,B)}_{\text{potential gain}}+e_A-e_{AB}.
$$

所以 $G_A<0$ 與「額外輸入含有資訊」可以同時成立。容量、正則化、表示瓶頸及跨期漂移都可能改變後兩項。實測只估到左邊。把 $A$ 和 $B$ 對調得到 $G_B$。若融合只贏過 A，仍有必要比較直接改用 B 的成本。

再用同一個融合模型計算 $S=R(f_{AB}(A,\widetilde B))-R(f_{AB}(A,B))$，其中 $\widetilde B$ 是錯配輸入。$S$ 量測特定干擾下的敏感度。錯配可能製造罕見組合，不能單靠 $S$ 推斷互資訊或因果效果。若要部署，還要測真實的延遲、掉線與缺測。

### 三十秒的反例

執行 `python -m alignment.oracle`。令 A、B 為獨立公平位元，$Y=A\oplus B$。只看任一邊，最佳二元平方風險都是 0.25，兩者一起可降至 0。換成 $Y=A$，把判斷 A 的 0.9／0.1 機率與無關的 B 機率平均，平方風險由 0.01 增為 0.13。這兩個例子只需枚舉四格。另有 B 完全複製 A 的情況。

## 同一個問題，四種實際測法

| 資料 | A 與 B | 合併方式與錯配 | 評估單位 |
|---|---|---|---|
| CIFAR-10 | A 是十個類別的文字提示，B 是每類 16 張訓練圖的特徵原型，查詢圖片固定 | 凍結 TinyCLIP，分別單位化，取兩向量和再單位化。錯配把 B 的類別循環移一格 | 每類前 100 張測試圖片，共 1,000 張。按類別分層重抽 |
| BCI IV-2a | 同一筆腦波的 8–13 與 13–30 Hz，兩組各 22 個 log power | 第一場各人分開訓練，第二場測試。錯配按人在第二場循環位移 B 一個試次 | 9 人，測試共 2,592 次。先在每人內平均，再重抽人 |
| PTB-XL | 肢體導程與胸前導程各六條，每條七項統計 | 240 人擬合，保留第九折 80 人不用，120 人測試。只在測試中將胸前特徵按既定抽樣順序移一人 | 每人一筆，五個二元目標各自擬合，按病人重抽。僅供方法研究 |
| ETT 四組 | 過去一天的 OT 與六個負載變數 | 只讀預測起點以前的資料。錯配把負載再往前移一天，維持時刻。只用 B 時仍須預測 OT | 每 24 步預測接下來 24 步，按週長環形區塊重抽 |

前三者的主指標是 Brier，最後一組是 MSE。錯配皆只改測試期的 B。EEG、ECG 與 ETT 都是**單一來源的多視角實驗**，沒有把不相關的病人、圖文或感測器拼成配對。這些實驗驗證比較方式，沒有訓練一個橫跨所有領域的模型。

- **圖文。** 圖片前處理與分類提示沿用 [V5](../bench/vision.py)。每類訓練圖取檔內前 16 張。分類機率用 $\mathrm{softmax}(10\cos(z,w))$，倍率固定，未做溫度校正。B 和融合多用了 160 筆標記資料，與 A 的差異含監督預算。圖片與文字原型共用視覺編碼器的對齊空間。這是自訂原型比較，與 [Tip-Adapter](https://arxiv.org/abs/2207.09519) 的快取加權做法有別。
- **生理訊號。** 沿用 [V6 前處理](../bench/eeg_features.py) 和 [V5 心電切分及特徵](../bench/ecg.py)。標準化器只看訓練列，接 Logistic Regression，$C=0.1$。雙頻帶採 V6 的收縮共變異數對角，濾波在完整試次上進行，無即時解碼主張。導程或頻帶在單組內亦可能彼此相關。
- **時間序列。** 一個月按 30 天，前 12 個月訓練，自第三天開始取起點，最後 4 個月測試，每組時資料 120 個、分資料 480 個起點。標準化後 Ridge 係數固定為 100。看到結果後另以第 13–16 個月獨立為三種輸入從 1、10、100、1000、10000 選係數，沒有併入訓練，標記為事後分析。兩種設定在四組資料上都出現 $G_A<0$。額外六組歷史使輸入維度變為七倍，尚未隔離維度與分布移動的影響。
- **判讀。** TinyCLIP 的 A、B、融合準確率為 72.1%、71.4%、75.1%。以 Brier 衡量，B 減融合約 −0.0003，95% 配對區間包含零。準確率上升不能單獨支持機率品質改善。完整七組及 ETT 敏感度列於[配對表](tables.md)。所有區間各抽 5,000 次，只涵蓋固定模型下的測試樣本變異。

**心電的兩種判讀。** PTB-XL 的肢體導程 Brier 為 0.1323，加入胸前導程後為 0.1265。改善 0.0058，95% 配對區間為 −0.0067 至 +0.0177。把胸前資訊配到另一人會讓損失增加 0.0462，區間為 +0.0249 至 +0.0688。模型對錯配敏感，仍缺乏證據判定合併優於只用肢體導程。

## 重跑與查核

在專案根目錄使用 [Python 3.12 及 CPU 套件](../bench/README.md)，來源條件見[資料卡](../bench/sources.md)。CIFAR-10 額外訓練檔的[固定版本及摘要](fetch.py)與測試檔同一 revision。ECG 只用訊號與標記，下載組沿用 V5。原始訊號和逐人預測不進 Git。

```bash
python -m alignment.oracle
python -m alignment.report
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export ATLAS_DATA="$HOME/.cache/atlas-v8/raw"
export ATLAS_WORK="$HOME/.cache/atlas-v8/work"
python -m alignment.fetch --fetch
python -m bench.fetch ecg
for group in image eeg ett ecg; do python -m alignment.study "$group"; done
python -m alignment.sensitivity
python -m alignment.report "$ATLAS_WORK"
```

前兩行只需 Python 標準函式庫。圖文、EEG、ETT 使用 [28 個固定檔案](fetch.py)，執行時再次核對。ECG 讀取 [PhysioNet 摘要表](../bench/manifest.json)、兩個 CSV 和 440 組訊號、標頭。生理資料的子集分數不提供臨床診斷或驗證依據。

進一步閱讀 [What Makes Training Multi-Modal Classification Networks Hard?](https://arxiv.org/abs/1905.12681)、[What Makes for Good Views for Contrastive Learning?](https://arxiv.org/abs/2005.10243) 及 [Modality Competition](https://arxiv.org/abs/2203.12221)。上述條件風險恆等式是本章的分析工具，實測和原論文的不同證據各自保留。
