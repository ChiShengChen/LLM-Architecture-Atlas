# 遮住一段線，模型在學什麼？

[← 時間序列分冊](../README.md)　·　[比較綜述](../review.md)　·　[觀看或下載 MP4](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/Time-Series-FM-zh-TW.mp4)　·　[繁中 SRT](Time-Series-FM-zh-TW.srt)

[![時間序列基礎模型，通用預測、EEG 與 ECG](cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/Time-Series-FM-zh-TW.mp4)

[另看 EEG 專題短片與逐字稿](eeg.md)　·　[LCM 架構與實作](../models/lcm.md)

全長 02:32，1920 × 1080，24 fps。八個章節各 19 秒。影片採用 AI 合成台灣華語旁白與原創配樂。這版旁白為合成初版，第二章部分音節與片尾「位置」的咬字較弱，可搭配畫面上的繁中字幕或以下逐字稿閱讀。

片中波形、心搏、通道名稱與資料切分皆為教學示意。片中每 100 點切一段的數字供心算練習，各模型採用的片段長度請參考對應圖解。

## 00:00　遮住一段線，模型在學什麼？

看這條線。假如我把最後一段遮起來，你會猜它接下來怎麼走？如果遮住的是中間，你還能參考右邊的線索。同一筆資料，考的卻是兩種能力。

**預測、補值與辨識**　·　[MOMENT](../models/moment.md)　·　[TS2Vec](../models/ts2vec.md)

## 00:19　一千個點，還是十個片段？

模型一次要讀多少資料？一種做法，把數值分成一格一格來讀。另一種做法，把連續一百個點打包。這樣，一千個點，就變成了十個片段。

**數值量化　／　分段投影**　·　[Chronos · T5](../models/chronos.md)　·　[PatchTST](../models/patchtst.md)　·　[TimesFM · original](../models/timesfm.md)

## 00:38　一條預測線，夠嗎？

假設我們想知道，明天晚上會用多少電。只畫一條線，看不出有多大的變化。我們可以再畫出一個範圍。最後，拿沒看過的日子，檢查它到底有多準。

**點預測　／　分位數**　·　[Chronos-Bolt](../models/bolt.md)　·　[Chronos-3 · Base](../models/chronos3.md)　·　[TimesFM 2.5 · 200M](../models/timesfm25.md)

## 00:57　明天的資料，今天拿得到嗎？

如果知道明天放假，今天就能用這條線索。但明天實際用了多少電，今天還不知道。所以，要先把時間切開，再整理資料。否則，模型可能早就看過答案。

**多變量　／　時間切分**　·　[t₀ · alpha / beta](../models/t0.md)　·　[Chronos-2](../models/chronos2.md)　·　[Timer-XL](../models/timerxl.md)

## 01:16　腦波換了順序，答案要變嗎？

現在來看腦波。每條線，來自不同的位置。如果把線和位置標籤一起換個順序，其實，我們看到的還是同一份資料。但如果只換標籤，位置就對不上了。

**EEG　／　位置與通道**　·　[REVE](../models/reve.md)　·　[CBraMod](../models/cbramod.md)　·　[BrainOmni2](../models/brainomni2.md)

## 01:35　同樣的心跳，波形也相同嗎？

再看看這兩段心電圖。兩次心跳之間，隔的時間一樣長。可是，放大其中一段，波形的寬度卻不同。如果只留下心跳的間隔，就看不出這個差別。

**ECG　／　節律與形狀**　·　[HeartLang](../models/heartlang.md)　·　[ST-MEM](../models/stmem.md)　·　[ECG-FM](../models/ecgfm.md)

## 01:54　分數很高，換個人呢？

把一個人的紀錄，切成很多小段。如果隨機分組，同一個人可能出現在兩邊。想知道換個人還準不準，就先把人分開，再把每個人的紀錄切成小段。

**受試者切分　／　資料洩漏**　·　[CLOCS](../models/clocs.md)　·　[EEGPT](../models/eegpt.md)　·　[LEAF · v3](../models/leaf.md)

## 02:13　怎麼讀一篇時間序列論文？

讀下一篇論文時，先問三個問題。要猜未來，還是補回中間缺少的部分？模型保留了哪些時間和位置的線索？最後，測試用的資料，真的沒看過嗎？

**任務、輸入與測試對象**　·　[BIOT](../models/biot.md)　·　[SleepFM · ICML](../models/sleepfm.md)　·　[SleepFM · Clinical](../models/clinical.md)

想驗證畫面中的現象，可以在 repo 根目錄執行 `python timeseries/experiments.py`。[對照實驗與結果](../review.md) 列出時間洩漏、通道換序、受試者切分與峰距反例。
