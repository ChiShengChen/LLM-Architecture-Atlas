# 從一段腦波到可遷移的表示

**Chi-Sheng Chen（陳麒升）的 EEG 研究選讀　/　2021–2026**

[← 時間序列分冊](README.md#eeg)　·　[LCM 原論文與雙分支圖](models/lcm.md)　·　[影片與逐字稿](video/eeg.md)　·　[程式和文獻表](index.csv)　·　[公開著作清單](https://chishengchen.github.io/publications.html)

一頂腦波帽換成另一頂，電極數量、順序和位置都可能變。模型可以把不同數量的通道投影到相同寬度，也可以只保留各通道之間的關係。兩種做法各自捨棄了什麼？以下從 **Large Cognition Model** 出發，沿著這個問題讀到共變異數詞元、跨場次實驗與腦波影像對齊。

[![LCM 與 SPD 的五章動畫，點圖播放或下載](video/eeg-cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4)

[觀看 1 分 35 秒專題動畫](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4)　·　[繁中字幕](video/EEG-LCM-zh-TW.srt)　·　[CPU 驗證結果](lcm_run.json)

**[跨人、跨場次與校正曲線](../bench/eeg.md)**　·　[三種子 LCM 重作](models/lcm.md#lcm-reproduction)　·　[真實腦波與隨機標籤對照](../bench/failures.md)

## 十三篇圖解怎麼讀

按研究問題串起公開論文、合著研究與軟體。每列連到一篇圖解、優缺點、原始依據與可執行範例。LCM 已計入 EEG 主表，其餘 12 篇是專題延伸。QEEGNet 的兩篇研究各有不同的比較設計。NECOMIMI 兩個版本合讀。ACTSNet v2 依程式文件收錄。

| 路線 | 版本與圖解 | Chi-Sheng Chen 的角色 | 應該追問的問題 |
|---|---|---|---|
| 自監督預訓練 | 2025 [LCM](models/lcm.md) | 第一作者 | 對齊與重建各用了哪些位置？ |
| 幾何表示 | 2026 [SPD Token Transformer](models/spdeeg.md) | 第一作者 | 矩陣裡還剩多少時序資訊？ |
| 跨場次機制 | 2026 [CTNet + GRN](models/ctgrn.md) | 第一作者 | 新增 32 個參數後，逐試次反應本身有用嗎？ |
| 臨床時序分類 | 2021 [ACTSNet](models/actsnet.md) | 碩士論文作者 | 建立分類原型時用了哪些受試者？ |
| 跨資料集檢驗 | 2023 [額葉 EEG 研究](models/frontal.md) | 第二作者 | 訓練和部署的收案來源相同嗎？ |
| 頻帶與原型 | 2026 [ACTSNet v2](models/actsnet2.md) | 公開專案維護者 | 頻帶融合與雙曲距離各自貢獻多少？ |
| 混合量子編碼 | 2024 [QEEGNet](models/qeegnet.md) | 第一作者 | 卷積之後的電路量測如何變成分類特徵？ |
| 多任務評估 | 2025 [QEEGNet 跨任務研究](models/qeegcross.md) | 第一作者 | 同一設計換到 ERN 或 P300 還有用嗎？ |
| EEG 與影像檢索 | 2024 [Mind’s Eye / MUSE](models/museeeg.md) | 第一作者 | 相對幾何吻合就能找回配對影像嗎？ |
| 量子跨模態對比 | 2025 [QMCL](models/qmcl.md) | 第一作者 | 兩個編碼器與溫度怎麼影響排序？ |
| EEG 條件生成 | 2024–2025 [NECOMIMI](models/necomimi.md) | 預印本獨作，期刊版共同第一作者 | 類別正確和還原特定影像如何區分？ |
| EEG 與中文 | 2025 [EEG2TEXT-CN](models/eegtextcn.md) | 第三作者 | 扣除已知前文，訊號還多貢獻多少？ |
| 即時系統 | 2024 [Psycho Gundam](models/psychogundam.md) | 共同貢獻，列名第一 | 分類錯誤如何變成連續的誤觸發？ |

## 1　通道數量對齊，位置也對齊了嗎？

[![LCMv1 公開重作版的預訓練與分類架構](diagrams/lcm-pretraining.svg)](models/lcm.md)

[LCM 原始預印本](https://arxiv.org/abs/2502.17464) 的核心是先映射通道，再用兩個相關的目標學習。以 [LCMv1 公開重作版](https://github.com/ChiShengChen/LCMv1/tree/ed9f15b952ebb9b6812db4c0a508387488a760c3) 為例，在某一時刻，把通道值記為 $x$，線性映射記為 $Wx+b$。交換兩個輸入通道得到 $Px$。要讓投影仍然相同，可以同步把權重欄位改為 $WP^\top$，因為 $P^\top P=I$。

執行 `python timeseries/demo.py lcm`，同一個樣本的輸出從 4 變成 4.5，同步重排權重後回到 4。若電極本身消失，已經沒有完整的反向排列。因此「接受不同通道數」和「少了電極仍有相同表現」需分開驗證。這也呼應 [BrainOmni2 的換序實驗](models/brainomni2.md)。

| 架構 | 壓縮位置 | 按相同條件比較時應保留的控制組 |
|---|---|---|
| [LCM](models/lcm.md) | 通道線性映射、時間片段 | 固定對照映射、遮罩比例與雙目標消融 |
| [EEGPT](models/eegpt.md) | 空間編碼與時間預測 | 分別關閉表示對齊與波形重建 |
| [CBraMod](models/cbramod.md) | 空間與時間注意力分工 | 相同前處理和標記量，另報計算與記憶體 |
| [REVE](models/reve.md) | 空間座標與時間 | 正確座標、座標擾動、完全移除座標 |
| [SPD Token Transformer](models/spdeeg.md) | 頻帶內共變異數 | 相同頻帶的上三角、對數、平方根與原始波形 |

### 三種證據分開記

- **原論文**　[表 2](https://arxiv.org/html/2502.17464v1) 中，LCM 在 BCIC-2A、2B 有預訓練與無預訓練的平衡準確率分別相差 +9.03、+6.98 個百分點。這兩個差值無法拆出通道映射、對齊和重建各自的貢獻。
- **公開重作版**　[專案說明](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/README.md) 註明原始成績尚待重現。[三種子紀錄](models/lcm.md#lcm-reproduction)顯示，BCIC-2A 未預訓練 32.12%、v2 為 36.40%、v3 為 34.61%。v2 與原文相差 25.26 個百分點。兩版的預訓練來源、訓練輪數與受試者紀錄都要對帳。
- **本圖鑑驗證**　以合成資料執行一次完整大小的預訓練模型前向與反向傳播，重算兩項損失，並檢查教師更新與分類頭。352 個詞元中遮住 264 個。這是程式行為測試，沒有重訓模型或使用受試者紀錄。[步驟與環境](models/lcm.md) · [輸出 JSON](lcm_run.json)

## 2　保留空間關係，會失去哪些時間線索？

將一段已選定頻帶且各通道去均值的波形寫成 $X\in\mathbb{R}^{C\times T}$。空間樣本共變異數為 $XX^\top/(T-1)$。用相同排列矩陣 $Q$ 同步重排全部通道的時間點，得到

$$\frac{(XQ)(XQ)^\top}{T-1}=\frac{XQQ^\top X^\top}{T-1}=\frac{XX^\top}{T-1}.$$

動畫 00:57 與 `python timeseries/demo.py spdeeg` 使用同一組三通道、八時間點資料。波形歐氏距離變成 7.874008，但兩張共變異數表逐列比較的最大距離是 0。只對這張表做矩陣平方根或矩陣對數，無法恢復剛才丟掉的時間順序。**若在濾波前打亂，分頻後的資料就可能不同**，因此這個反例限定於已經分頻的單窗。

[原文](https://arxiv.org/abs/2601.21521v1) 的一個詞元與多頻帶設定也應分開看。只有一個詞元時，每個注意力頭的 softmax 只有一格，權重必為 1。三個頻帶的詞元可以互相比較，但頻帶順序和逐時刻順序是兩種資訊。要測跨頻互動，先固定三個頻帶，再比較平均池化、等參數 MLP 和自注意力。

## 3　平均分數的差異來自模組，還是實驗流程？

[QEEGNet 後續研究表 2、3](https://arxiv.org/html/2503.00080v1) 讓同一個架構問題在四個資料集上接受檢驗。下表列出原文準確率，第四欄按顯示值相減。各資料集有各自的訓練和驗證程序。

| 資料集 | EEGNet | QEEGNet | 差值（百分點） |
|---|---:|---:|---:|
| BCIC-IV-2a 測試集 | 37.70% | 38.10% | +0.40 |
| BCIC-IV-2b | 73.21% | 72.62% | −0.59 |
| KaggleERN | 70.19% | 70.65% | +0.46 |
| PhysioP300 | 64.37% | 64.86% | +0.49 |

第一篇 [SiPS 研究表 II](https://arxiv.org/html/2407.19214v1) 中的 42.1% 是驗證結果。拿它與 37.70% 的測試結果相減會混淆評估階段。四套資料的差值方向不一致，也不足以推論硬體加速或量子優勢。

[CTNet + GRN](https://arxiv.org/abs/2611.39636) 則把問題縮小到每個試次的通道增益。作者將 GRN 和等參數的靜態仿射層放在相同位置，使用相同訓練種子。下表的數字是 **GRN 相對原始 CTNet** 的差值。

| 同人跨場次 | 準確率變化（百分點） | 95% 受試者重抽區間（百分點） |
|---|---:|---:|
| IV-2a | +0.25 | [−0.06, +0.56] |
| IV-2b | −0.02 | [−0.21, +0.15] |

兩個區間都包含零。IV-2a 原始 CTNet 在三種流程的準確率範圍是 76.47% 到 81.71%。這個跨流程範圍與同流程配對差測的是不同問題。比較新增層時，先鎖定切分、標準化、增強及模型選擇方式，再問動態成分是否值得保留。

## 4　同一個腦波表示可以回答哪些問題？

[Mind’s Eye](models/museeeg.md) 比較 EEG 與影像在同批樣本中的相似度結構。將四個向量同時旋轉九十度，內部 Gram 矩陣完全相同，與未旋轉影像逐一配對卻可能全錯。[QMCL](models/qmcl.md) 從編碼器著手，示範另外檢查正溫度縮放為何能改變機率而不改變名次。

[NECOMIMI](models/necomimi.md) 再接影像生成器。應先評估條件向量能否在同一類別中找回正確的刺激，之後固定生成種子，把 EEG 換成錯配或空條件。[EEG2TEXT-CN](models/eegtextcn.md) 可以做類似的測試，固定前文後交換腦波。準確率、檢索、影像品質和文字生成分開計分。

若目標是部署，還有兩種不同的外推風險。[額葉 EEG 研究](models/frontal.md) 比較不同收案來源。[Psycho Gundam](models/psychogundam.md) 將辨識結果連到連續決策，但單人原型無法直接證明跨人效果。比較 [ACTSNet](models/actsnet.md) 及 [v2](models/actsnet2.md) 時，也要確認測試受試者沒有進入訓練原型或調參流程。

## 重跑與查核

```bash
python timeseries/demo.py lcm
python timeseries/demo.py spdeeg
python timeseries/demo.py ctgrn
python timeseries/demo.py museeeg
python timeseries/demo.py qeegnet
```

十三個教學實驗使用標準函式庫。[LCMv1 的另一個測試](lcm_check.py) 需要 PyTorch 和上游程式，版本及操作見 [LCM 篇](models/lcm.md)。每篇開頭分列論文和程式。找不到該版公開實作時，保留查核狀態，CSV 的程式網址留空。作者參與和軟體歸屬依公開論文署名、專案及[作者頁](https://github.com/ChiShengChen/ChiShengChen)判讀。文獻數據取自上述來源，這十三篇附帶示範使用合成資料。獨立的[公開訊號評估](../bench/eeg.md)另列資料與結果。
