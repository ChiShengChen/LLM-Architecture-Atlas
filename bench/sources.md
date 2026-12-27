# 實測版本、授權欄位與資料交集

[重跑實驗](README.md) · [SHA-256 與固定網址](manifest.json)

## 九份權重

下列為下載當時模型卡的授權標籤。模型檔、訓練資料、程式與商業部署可能涉及不同條款。請直接查所選 revision。這個 repo 只提供載入器與摘要。TinyCLIP 的 8M 與 3M 是發布名稱中的分支標示。完整模型包含詞嵌入等參數，本機實際讀到 23,446,017 個參數。

| 權重與固定 revision | 原始依據 | 作者程式 | 模型卡標示 |
|---|---|---|---|
| [Pythia 14M](https://huggingface.co/EleutherAI/pythia-14m/tree/cf967c0a9a04383db6f7b1108d86b2962634b4ac) · [31M](https://huggingface.co/EleutherAI/pythia-31m/tree/e556ace21b489575e94e9d50b6dad2fcc7419679) | [Pythia](https://arxiv.org/abs/2304.01373) | [EleutherAI](https://github.com/EleutherAI/pythia) | Apache-2.0 |
| [TinyCLIP ViT-8M/16 Text-3M](https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M/tree/a2a8c6eaa2549ad66eb7c31b85022bf58273a26c) | [ICCV 2023](https://arxiv.org/abs/2309.12314) | [Microsoft](https://github.com/microsoft/Cream/tree/main/TinyCLIP) | MIT |
| [Bolt Tiny](https://huggingface.co/amazon/chronos-bolt-tiny/tree/b2a474ce261ca45f27a2113e01fc731cf34f9095) · [Mini](https://huggingface.co/amazon/chronos-bolt-mini/tree/45d786f01ea3f5a3aa89da750b4ffc276122e111) | [Bolt 模型卡](https://huggingface.co/amazon/chronos-bolt-mini) · [早期 Chronos 論文](https://arxiv.org/abs/2403.07815) | [Amazon](https://github.com/amazon-science/chronos-forecasting) | Apache-2.0 |
| [Granite TTM R2](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2/tree/d6a79570cac0f33d526601cd3a0fc7c80a8f9a2f) | [TTM](https://arxiv.org/abs/2401.03955) | [IBM](https://github.com/ibm-granite/granite-tsfm) | Apache-2.0 |
| [HuBERT-ECG Small](https://huggingface.co/Edoardo-Coppola/hubert-ecg-small/tree/eca1c5af82da493a86a2bf0a89733234c9c3617d) | [論文](https://doi.org/10.1101/2024.11.14.24317328) | [HuBERT-ECG](https://github.com/Edoar-do/HuBERT-ECG) | **CC BY-NC 4.0** |
| [CBraMod 轉換版](https://huggingface.co/braindecode/cbramod-pretrained/tree/f97752d786867c45e8da6a18c22d2ed542592b6e) | [論文](https://arxiv.org/abs/2412.07236) | [CBraMod](https://github.com/wjq-learning/CBraMod) | BSD-3-Clause |
| [EEGPT 轉換版](https://huggingface.co/braindecode/eegpt-pretrained/tree/219dd7b2d1e294007ea88b0a4dfec73b90bd2b6e) | [論文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4540d267eeec4e5dbd9dae9448f0b739-Abstract-Conference.html) | [EEGPT](https://github.com/BINE022/EEGPT) | BSD-3-Clause |

## 輸入清單

| 組別 | 版本、引用與範圍 | 檔數，含模型 | 已驗證位元組 |
|---|---|---:|---:|
| language | [WikiText-2 raw v1](https://huggingface.co/datasets/Salesforce/wikitext) 測試集及 [MMLU-Pro 測試集](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro) | 12 | 98,258,706 |
| vision | [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) 的 [Parquet 版](https://huggingface.co/datasets/uoft-cs/cifar10) 測試集 | 5 | 119,982,277 |
| forecast | [ETDataset](https://github.com/zhouhaoyi/ETDataset/tree/1d16c8f4f943005d613b5bc962e9eeb06058cf07/ETT-small) 四個小型檔 | 10 | 147,868,415 |
| eeg | [BNCI 001-2014](https://bnci-horizon-2020.eu/database/data-sets) · [BCI IV-2a 協定](https://www.bbci.de/competition/iv/desc_2a.pdf) · [PhysioNet EEGMMIDB 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) | 119 | 1,147,228,033 |
| ecg | [PTB-XL 1.0.3](https://physionet.org/content/ptb-xl/1.0.3/) · [資料論文](https://doi.org/10.1038/s41597-020-0495-6) | 885 | 147,608,308 |

共 1,031 個檔案。清單直接指定 55 個檔案，含兩個 PhysioNet 官方摘要表。下載器先核對這兩份表，再依表中 SHA-256 核對 96 份腦波紀錄、440 組心電標頭與波形。PTB-XL 的抽樣由固定版 CSV 及 [Python 程式](cohort.py) 重建，專案不另列病人 ID。其餘固定檔案的摘要由本專案依實際使用的位元組產生，用於偵測版本差異。

## 在讀分數之前判斷資料是否重疊

| 配對 | 本次能支持的描述 | 仍不清楚的地方 |
|---|---|---|
| EEGPT × EEGMMIDB | [模型卡](https://huggingface.co/braindecode/eegpt-pretrained#training-data) 列出 PhysioMI 全 109 人的運動想像及實際運動資料。**預訓練來源重疊** | 沒有逐窗訓練清單，不能據此聲稱測試標籤被使用。也不能算全新受試者的預訓練外驗證 |
| CBraMod × 本次兩組 EEG、EEGPT × IV-2a | [CBraMod 卡](https://huggingface.co/braindecode/cbramod-pretrained) 列 TUH EEG。EEGPT 卡未列 IV-2a | 未跨來源比對每個原始訊號，僅能說列出的資料名稱不同 |
| HuBERT-ECG × PTB-XL | 下游分折後檢查人員互斥 | 無逐人預訓練清單，無法證明與預訓練獨立 |
| Pythia、TinyCLIP 與測試內容 | 不微調，以公開測試切片推論 | 未逐文段或影像查近重複，未知訓練語料、教師或蒸餾造成的曝光 |
| TTM、Bolt × ETT | 下游不更新權重，歷史截於預測起點 | 未逐版本核對全部預訓練與開發選模過程，不能據此宣稱完全未見 |

資料集有交集、分類標記被提前使用、測試組參與調參是三種不同情況。遇到來源重疊仍可量化固定表示對下游任務的用途，結論要保留資料範圍。
