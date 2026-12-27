# 換一頂腦波帽，還能比較嗎？

[← EEG 研究專題](../eeg.md)　·　[時間序列總覽影片](README.md)　·　[觀看或下載 MP4](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4)　·　[繁中 SRT](EEG-LCM-zh-TW.srt)

[![LCM 與空間共變異數](eeg-cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4)

01:35，1920 × 1080，24 fps。採用 AI 合成台灣華語旁白與本系列原創配樂。旁白以分段錄音剪接，少數字音較弱，尤其第四章結尾與片尾。以下保留原講稿與字幕文字。畫面使用合成訊號。第一至三章講解公開程式的資料流，第四章是空間統計的反例，第五章回到原論文結果。

## 00:00　換一頂腦波帽，還能比較嗎？

想像一下，今天換了一頂腦波帽。電極的數量變了，排列也不同。這個模型先把各條訊號加權組合，來讀不同的紀錄。

[LCM 模型與版本](../models/lcm.md)　·　[原論文第 2 節](https://arxiv.org/html/2502.17464v1)

兩組電極圖是兩筆分開處理的示意。線性映射前要確認通道順序與補零規則，電極位置不會自動校正。

## 00:19　四秒鐘，可以切成幾段？

來看作者公開的重作版。每一條訊號，四秒切成十六段。二十二條合起來，一共有三百五十二段。訓練時，隨機遮住其中的四分之三。

[預設設定](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/lcm/config.py)　·　[CPU 形狀記錄](../lcm_run.json)

四秒 1,024 點，每段 64 點，每通道得到 16 段。22 個映射通道合計 352 個位置，其中 264 個替換為遮罩詞元，88 個仍可見。

## 00:38　同一段腦波，兩種學習目標

老師看得到全部，學生只看得到一部分。學生要學會兩件事。一個是讓自己的理解，接近老師。另一個，是把遮住的波形補回來。

[雙分支細圖](../diagrams/lcm-pretraining.svg)　·　[預訓練程式](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/lcm/model/lcm.py)

對齊誤差涵蓋全部詞元。重建只比較遮住的部分。教師編碼器權重由學生編碼器的移動平均更新。

## 00:57　如果把時間順序打亂呢？

換個角度，我們只看通道之間的關係。把所有通道的時間點，一起打亂。波形變了，通道之間的共變異數卻沒變。所以只看這張表，就讀不回先後順序。

[SPD Token Transformer](../models/spdeeg.md)　·　[時間換序推導](../eeg.md)

執行 `python timeseries/demo.py spdeeg`，可得到畫面中的 3 × 3 共變異數表。這一段限定於已分頻的同一個窗。

## 01:16　原論文和重作版，差在哪裡？

回到最初的問題，預先訓練有幫助嗎？在這兩組資料上，原論文的分數都有提高。不過，作者也特別提醒，後來公開的程式，還沒重現當年的分數。

[原論文表 2](https://arxiv.org/html/2502.17464v1)　·　[重作版說明](https://github.com/ChiShengChen/LCMv1/blob/ed9f15b952ebb9b6812db4c0a508387488a760c3/README.md)

兩組長條圖皆取原文平衡準確率。此處以百分點相減，沒有用合成輸入驗證論文成績。
