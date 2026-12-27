# 實測表與外推誤差

[研究設計](README.md) · [逐格預測與誤差](analysis.json) · [CPU 訓練曲線](byte.json) · [等算力重跑](matched.json) · [官方紀錄摘錄](pythia.json)

![兩個模型尺寸和訓練步數熱圖，虛線是未納入擬合的資料](grid.svg)

## 每個尺寸的最終獨立測試

每次只在第 2,048 步計算測試損失。標準差跨四個初始值，並未重抽文本。

| 寬度 | 參數 | 測試 NLL，nat/byte | 種子標準差 | bits/byte |
|---:|---:|---:|---:|---:|
| 32 | 35,136 | 2.03130 | 0.00939 | 2.93054 |
| 48 | 71,136 | 1.96117 | 0.01795 | 2.82937 |
| 64 | 119,424 | 1.92848 | 0.01055 | 2.78221 |
| 96 | 252,864 | 1.85151 | 0.01533 | 2.67116 |
| 128 | 435,456 | 1.81033 | 0.01554 | 2.61176 |

## 外推與基準

本庫用驗證 NLL，官方紀錄用 ln PPL。每列誤差為該矩形之外各點的平均絕對誤差。各點等權，不同資料集的量尺不可相加。

| 來源 | 留出 | 點數 | 冪律 | 沿用邊界 |
|---|---|---:|---:|---:|
| CPU | 最大模型 | 5 | 0.04516 | 0.04413 |
| CPU | 最長訓練 | 4 | 0.03890 | 0.19117 |
| CPU | 兩者交點 | 1 | 0.06974 | 0.25573 |
| CPU | 合計 | 10 | 0.04512 | 0.12411 |
| Pythia | 最大模型 | 5 | 0.85701 | 0.11934 |
| Pythia | 最長訓練 | 6 | 0.77532 | 0.17003 |
| Pythia | 兩者交點 | 1 | 0.14814 | 0.25796 |
| Pythia | 合計 | 12 | 0.75709 | 0.15623 |

### 擬合係數及事後敏感度分析

| 資料 | α | β | 留出點 | 冪律 MAE | 沿用邊界 MAE |
|---|---:|---:|---:|---:|---:|
| CPU 四種子均值 | 0.0344 | 0.1227 | 10 | 0.04512 | 0.12411 |
| Pythia 全時段 | 0.1427 | 0.2668 | 12 | 0.75709 | 0.15623 |
| Pythia 自 3,000 步起 | 0.1781 | 0.1826 | 11 | 0.43179 | 0.14403 |
| Pythia 自 13,000 步起 | 0.2041 | 0.1258 | 10 | 0.34241 | 0.15034 |

各起點使用剩餘時段重新擬合，留出點集合也跟著縮減。本庫四個種子各自擬合所得的 α、β 範圍為 0.0310–0.0401、0.1199–0.1258。

## 相近計算量下的比較

每格列出實際訓練步數與平均驗證 NLL，粗體只標示該列最低的均值。預算以十億次浮點運算為單位。兩種估計都略去逐元素操作。

| 估法 | 預算 | d=32 | d=48 | d=64 | d=96 | d=128 |
|---|---:|---:|---:|---:|---:|---:|
| 6ND | 93.92 | **435 / 2.4607** | 215 / 2.5892 | 128 / 2.6637 | 60 / 2.8835 | 35 / 3.1021 |
| 6ND | 187.84 | **870 / 2.2449** | 430 / 2.4419 | 256 / 2.5279 | 121 / 2.6256 | 70 / 2.7318 |
| 6ND | 375.68 | **1740 / 2.0511** | 860 / 2.1877 | 512 / 2.3644 | 242 / 2.5025 | 140 / 2.5745 |
| causal | 96.74 | **426 / 2.4733** | 213 / 2.5994 | 128 / 2.6637 | 61 / 2.8718 | 36 / 3.0861 |
| causal | 193.47 | **853 / 2.2581** | 427 / 2.4458 | 256 / 2.5279 | 122 / 2.6277 | 71 / 2.7246 |
| causal | 386.95 | **1705 / 2.0580** | 853 / 2.1867 | 512 / 2.3644 | 244 / 2.4996 | 142 / 2.5782 |

最偏離目標的一格為 1.20%。與主訓練重合的 68 次驗證損失逐一比對相同。這組重跑沿用相同種子，不能當成額外的獨立種子。

## 官方零樣本困惑度

每格連回原始 JSON。取 lambada_openai 的 ppl，未使用本庫的 WikiText-2 評測。

| Pythia | 1,000 步 | 3,000 步 | 13,000 步 | 33,000 步 | 73,000 步 | 143,000 步 |
|---|---:|---:|---:|---:|---:|---:|
| 70M | [4465.309](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-70m/zero-shot/70m_step1000.json) | [411.658](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-70m/zero-shot/70m_step3000.json) | [136.248](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-70m/zero-shot/70m_step13000.json) | [118.096](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-70m/zero-shot/70m_step33000.json) | [117.099](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-70m/zero-shot/70m_step73000.json) | [142.429](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-70m/zero-shot/70m_step143000.json) |
| 160M | [2591.451](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-160m/zero-shot/160m_step1000.json) | [135.017](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-160m/zero-shot/160m_step3000.json) | [49.689](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-160m/zero-shot/160m_step13000.json) | [37.072](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-160m/zero-shot/160m_step33000.json) | [28.551](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-160m/zero-shot/160m_step73000.json) | [38.065](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-160m/zero-shot/160m_step143000.json) |
| 410M | [4769.766](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-410m/zero-shot/410m_step1000.json) | [87.329](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-410m/zero-shot/410m_step3000.json) | [20.940](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-410m/zero-shot/410m_step13000.json) | [15.787](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-410m/zero-shot/410m_step33000.json) | [13.009](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-410m/zero-shot/410m_step73000.json) | [10.828](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-410m/zero-shot/410m_step143000.json) |
| 1.4B | [1683.435](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-1.4b/zero-shot/1.4b_step1000.json) | [44.178](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-1.4b/zero-shot/1.4b_step3000.json) | [13.484](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-1.4b/zero-shot/1.4b_step13000.json) | [8.994](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-1.4b/zero-shot/1.4b_step33000.json) | [6.843](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-1.4b/zero-shot/1.4b_step73000.json) | [6.086](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-1.4b/zero-shot/1.4b_step143000.json) |
| 2.8B | [2553.765](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-2.8b/zero-shot/2.8b_step1000.json) | [41.850](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-2.8b/zero-shot/2.8b_step3000.json) | [10.214](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-2.8b/zero-shot/2.8b_step13000.json) | [7.170](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-2.8b/zero-shot/2.8b_step33000.json) | [5.586](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-2.8b/zero-shot/2.8b_step73000.json) | [5.036](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-2.8b/zero-shot/2.8b_step143000.json) |
| 6.9B | [5821.820](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-6.9b/zero-shot/6.9b_step1000.json) | [45.709](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-6.9b/zero-shot/6.9b_step3000.json) | [9.857](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-6.9b/zero-shot/6.9b_step13000.json) | [6.310](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-6.9b/zero-shot/6.9b_step33000.json) | [5.078](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-6.9b/zero-shot/6.9b_step73000.json) | [4.449](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-6.9b/zero-shot/6.9b_step143000.json) |
| 12B | [4354.318](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-12b/zero-shot/12b_step1000.json) | [42.153](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-12b/zero-shot/12b_step3000.json) | [9.101](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-12b/zero-shot/12b_step13000.json) | [6.134](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-12b/zero-shot/12b_step33000.json) | [4.517](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-12b/zero-shot/12b_step73000.json) | [3.924](https://raw.githubusercontent.com/EleutherAI/pythia/a19eecb807ec2c79a39ebf18108816e6ffffc1d5/evals/pythia-v1/pythia-12b/zero-shot/12b_step143000.json) |
