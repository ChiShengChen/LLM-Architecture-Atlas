# LLM Architecture Atlas

## 中文版核對方式

在根目錄執行 `python -S -m leaderboard.check`，可離線檢查榜單數據、來源連結與生成資產的一致性。比較閉源模型時，請區分原廠披露的架構與教學範例。此檢查不下載權重，也不重跑排行榜上的模型。

**基礎模型架構圖鑑**　·　2018–2026　·　繁體中文

[逐年索引](#catalog) · [Python](#quickstart) · [排行榜](#results) · [看影片](#videos) · [EEG 專題](timeseries/eeg.md)

從 GPT-1 讀到多模態與生理訊號。為什麼只存 22 層權重，卻要做 44 次層計算？找到「藍盒」和「鑰匙」就能判斷鑰匙在哪一盒嗎？換一頂腦波帽，通道順序還重要嗎？點圖看架構與實驗。

<table>
<tr>
<th width="29%"><a href="#catalog">語言模型<br>152 篇</a></th>
<th width="40%"><a href="multimodal/README.md">多模態<br>49 篇</a></th>
<th width="31%"><a href="timeseries/README.md">時間序列<br>69 篇</a></th>
</tr>
<tr>
<td align="center"><a href="models/nanbeige-42.md"><img src="diagrams/nanbeige-42.svg" alt="Nanbeige 4.2 讓同一組 22 層權重執行兩趟"></a></td>
<td align="center"><a href="multimodal/models/clip.md"><img src="multimodal/diagrams/clip.svg" alt="CLIP 分別編碼影像與文字，再計算向量相似度"></a></td>
<td align="center"><a href="timeseries/models/lcm.md"><img src="timeseries/diagrams/lcm-pretraining.svg" alt="LCMv1 的教師與學生分支如何對齊表示和重建腦波"></a></td>
</tr>
<tr>
<td align="center"><b>Nanbeige</b><br><a href="docs/survey.md">架構演變</a><br><a href="docs/official.md">官方來源</a></td>
<td align="center"><b>CLIP</b><br><a href="multimodal/review.md">跨模態比較</a><br><a href="multimodal/index.csv">資料來源</a></td>
<td align="center"><b>LCMv1</b><br><a href="timeseries/review.md">時序綜述</a><br><a href="timeseries/index.csv">資料來源</a></td>
</tr>
</table>

[三冊索引 CSV](practice/crosswalk.csv) 共 **270 筆條目**。同一研究可從不同角度收錄，跨冊有重複。每篇附架構圖或公開介面圖、優缺點、來源與 Python 範例。只公開 API 的模型會標明可驗證的範圍。

**按任務閱讀**　[文件檢索 ColPali](multimodal/models/colpali.md) · [時間序列預測](timeseries/README.md#forecast) · [腦波 EEG](timeseries/README.md#eeg) · [心電 ECG](timeseries/README.md#ecg) · [其他生理訊號](timeseries/README.md#bio)

**作者研究**　[Chi-Sheng Chen 的 13 篇 EEG 作品](timeseries/eeg.md) 已計入時序分冊。先看 [LCMv1 預訓練架構](timeseries/diagrams/lcm-pretraining.svg)、[CPU 檢查](timeseries/lcm_run.json) 與 [三個種子的重作結果](timeseries/models/lcm.md#lcm-reproduction)，再比較 [SPD Token Transformer](timeseries/models/spdeeg.md) 保留的空間關係。

<a id="quickstart"></a>

## Python 快速開始

建議使用 Python 3.12。下載專案後，只用標準函式庫就能跑這四個範例，無需 API 金鑰或預訓練權重。

```bash
git clone https://github.com/ChiShengChen/LLM-Architecture-Atlas.git
cd LLM-Architecture-Atlas
python -m practice.cost nanbeige-42 --context 4096
python multimodal/demo.py colpali
python timeseries/demo.py lcm
python timeseries/demo.py heartlang
```

- **語言模型**　`calls` 顯示 22 層跑兩趟共 44 次。單一序列、FP16、兩趟分開存 KV 時，4,096 個詞元的 `kv_bytes` 換算為 704 MiB。把長度改成 262,144，估值升至 44 GiB。[計算假設](practice/training.md)
- **圖文檢索**　比較 `separate` 和 `bound`。在合成的紅藍盒子範例中，分開比對兩個詞會選到紅盒，要求兩者出現在同一處才會選到藍盒。[看推導](multimodal/models/colpali.md)
- **生理訊號**　LCM 範例會顯示 352 個片段中有 264 個被遮住。HeartLang 的兩組合成波形峰距同為 800 毫秒，半高寬卻相差 46 毫秒。[看心搏圖解](timeseries/models/heartlang.md)

<details>
<summary><b>安裝 PyTorch，驗證 22 層共享權重，或執行全部語言範例</b></summary>

在專案根目錄執行。Windows PowerShell 啟用環境請改用 `.venv\Scripts\Activate.ps1`。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python demo.py --list
python demo.py nanbeige-42
python labs/loop_depth.py
```

最後一行應得到 `physical_blocks = 22`、`block_calls = 44`。這個縮小寬度的實驗另比較共享權重與獨立副本的梯度。[實驗輸出](data/loop-depth.json) · [152 份範例結果](data/demo-results.jsonl) · [重現說明](docs/method.md#results)

```bash
python examples/gpt-1.py
python demo.py qwen-4 --length 24
python demo.py gpt-63-astra
python demo.py all > results.jsonl
python timeseries/experiments.py
```

預設使用隨機權重或合成案例。要量測預訓練模型的表現，請依[公開權重實驗指南](bench/README.md)準備額外套件、資料與權重。

</details>

<a id="results"></a>

## 實測與排行榜

**[V10 公開排行榜](leaderboard/README.md)** 按資料、切分、訓練預算與指標分成 **54 組**，每組獨立排名。2026-12-28 的 258 筆成績包含 215 筆本庫實測、42 筆 Pythia 作者評測重算、1 筆解析基準。

[語言](leaderboard/README.md#wiki-256)　·　[圖文](leaderboard/README.md#cifar-prompt)　·　[預測](leaderboard/README.md#etth2-48)　·　[EEG](leaderboard/README.md#bnci-zero)　·　[ECG](leaderboard/README.md#ptb-macro)　·　[成績 CSV](leaderboard/scores.csv)　·　[JSON 與來源](leaderboard/scores.json)　·　[新增結果](leaderboard/CONTRIBUTING.md)

### 有了新使用者的腦波標記，還會選同一個模型嗎？

用 BCI IV-2a 同一批資料測試兩種方法。9 位受試者在第二場共完成 2,592 個試次，先算每人的四分類平衡準確率，再對 9 人取平均。差值為 EEGPT 減去對數共變異數，單位是百分點。

| 可用的訓練資料 | EEGPT | 對數共變異數 | 差值與配對 95% 區間 |
|---|---:|---:|---:|
| [只用其他 8 人](leaderboard/README.md#bnci-zero) | 43.71% | 36.73% | +6.98 ［+2.55, +12.19］ |
| [加上本人 32 筆校正](leaderboard/README.md#bnci-k32) | 48.38% | 48.42% | −0.04 ［−2.33, +2.38］ |
| [只用本人第一場 288 筆](leaderboard/README.md#bnci-within) | 55.59% | 67.67% | −12.08 ［−16.59, −7.64］ |

EEGPT 在沒有個人標記時領先。加入 32 筆後，兩者幾乎打平，差值區間跨過零。只用本人第一場訓練時，對數共變異數領先。訓練資料的來源和數量都在變，無法把差距單獨歸因於預訓練。[校正曲線與限制](bench/eeg.md) · [九種方法全表](bench/eeg_tables.md)

### 再改一個條件，結論還成立嗎？

- **[V8　兩個頻帶對得上嗎？](alignment/README.md)** 在 IV-2a 用本人第一場訓練。只看 8–13 Hz 頻帶時，第二場的準確率為 52.20%。加入 13–30 Hz 後升至 61.84%。測試時把新增的頻帶循環錯開一個試次，準確率降到 43.17%。[實驗設計圖](alignment/flow.svg) · [圖文、EEG、ECG 與預測結果](alignment/tables.md)
- **[V9　同樣的算力，該加大模型嗎？](scaling/README.md)** 在 WikiText-2 上比較參數量為 35,136 和 435,456 的兩個模型，以每個位元組的負對數概似（nat/byte）衡量驗證損失。各訓練 2,048 步時，大模型的平均驗證損失較低（1.7904 對 2.0113）。用 `6ND` 估算，兩者各分配約 375.68 GFLOP 時，小模型可訓練 1,740 步，大模型只能訓練 140 步，此時小模型的損失較低（2.0511 對 2.5745）。[規模熱圖](scaling/grid.svg) · [逐格誤差和計算假設](scaling/tables.md)

**離線工具**　下載 [Atlas Lab 容量試算與校正曲線](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/practice/Atlas-Lab.html) 或 [Atlas Rank 互動排行榜](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/leaderboard/Atlas-Rank.html)，把 HTML 存到裝置後用瀏覽器開啟。可在本機切換比較條件。

<details>
<summary><b>V3–V7 實務篇與重現步驟</b></summary>

| 工程問題 | 方法與證據 |
|---|---|
| 哪些位置可以交換資訊？ | [V3 架構推導](practice/architecture.md) · [GQA、RoPE、SSM、SPD 的 Python 對照](practice/mechanisms.py) |
| 訓練、微調與部署要多少資源？ | [V4 訓練與推論成本](practice/training.md) · [容量估算程式](practice/cost.py) |
| 預訓練權重比簡單基準好多少？ | [V5 實驗協定](bench/README.md) · [數值與配對區間](bench/tables.md) |
| 換受試者或資料集後還有效嗎？ | [V6 跨人與跨域](bench/eeg.md) · [原始結果](bench/results/eeg.json) |
| 分數為什麼可能虛高？ | [V7 失敗案例與資料洩漏](bench/failures.md) · [權重來源與資料重疊](bench/sources.md) |

只需 Python 3.12 標準函式庫即可用 `python -S -m leaderboard.check` 核對 V8–V10 已保存的結果和報表。安裝根目錄的 PyTorch 套件後，可驗證圖鑑、執行測試，並產生可離線搜尋、比較兩款語言模型及匯出 SVG 的 `dist/Atlas.html`。

```bash
python tools/build.py --check
python -m unittest discover -s tests -v
python tools/build.py --html dist/Atlas.html
```

想比較不同時間序列的表示方式，可從 [Chronos-3 的預測分位數](timeseries/models/chronos3.md) 讀到 [BrainOmni2 的電極配置](timeseries/models/brainomni2.md)，再對照[同一模型如何連結 EEG 與 MEG](multimodal/models/brainomni2.md)。

[實務篇總覽](practice/README.md) · [檢查紀錄](https://github.com/ChiShengChen/LLM-Architecture-Atlas/actions/workflows/atlas-check.yml)

</details>

<a id="videos"></a>

## 四支華語短片

點封面播放或下載 MP4，點片名讀分章筆記。全系列約 9 分 51 秒，採 AI 合成華語旁白，附繁體中文字幕。

| 語言模型 · 03:50 | 多模態 · 01:54 |
|:---:|:---:|
| [![22 層怎麼執行 44 次？](video/cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/video/LLM-Evolution-zh-TW.mp4) | [![鑰匙在哪個盒子裡？](multimodal/video/cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/multimodal/video/Multimodal-FM-zh-TW.mp4) |
| [語言模型演變](video/README.md) · [字幕](video/LLM-Evolution-zh-TW.srt) | [圖文配對](multimodal/video/README.md) · [字幕](multimodal/video/Multimodal-FM-zh-TW.srt) |
| **時序與心電 · 02:32** | **EEG 專題 · 01:35** |
| [![相同的心跳間隔，波形也相同嗎？](timeseries/video/cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/Time-Series-FM-zh-TW.mp4) | [![換一頂腦波帽，還能比較嗎？](timeseries/video/eeg-cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4) |
| [時序遮罩](timeseries/video/README.md) · [字幕](timeseries/video/Time-Series-FM-zh-TW.srt) | [通道映射](timeseries/video/eeg.md) · [字幕](timeseries/video/EEG-LCM-zh-TW.srt) |

<a id="catalog"></a>

## 語言模型逐年索引

[2018](#2018)　[2019](#2019)　[2020](#2020)　[2021](#2021)　[2022](#2022)　[2023](#2023)　[2024](#2024)　[2025](#2025)　[2026](#2026)

[官方文獻、程式與權重](docs/official.md)　·　[比較表 CSV](data/comparison.csv)　·　[原始資料 JSON](data/models.json)　·　[規格與限制](docs/method.md)

截至 2026-12-27，按首次公開年份收錄 **152 個代表版本**。點模型名看設計取捨，點「圖」開啟 SVG，點「示範」讀本專案的 Python 程式。官方欄會依可取得的資料列出論文、技術報告、模型卡或公告。

- **91 個結構案例**用縮小的隨機權重檢查機制。80 個主要依公開設定或模型卡繪製，9 個另參考社群轉換設定，2 個依論文或局部披露繪製。
- **61 個 ◌ 介面案例**呈現已公開行為或訓練流程，未披露的內部尺寸留空。SDK 指供應商的 API 用戶端。12 款另附[選用的真實 API 呼叫](docs/method.md#live)，啟用後可能產生費用。

<details>
<summary><b>三條閱讀路線、四張架構圖與表格符號</b></summary>

| 想弄懂什麼 | 建議順序 | 對照重點 |
|---|---|---|
| Transformer 的基本結構 | [GPT-1](models/gpt-1.md) → [GPT-2](models/gpt-2.md) → [LLaMA](models/llama.md) → [Llama 2](models/llama-2.md) | 正規化的位置、Q 與 KV 頭數 |
| 推論記憶體 | [Mistral](models/mistral.md) → [Mixtral](models/mixtral.md) → [DeepSeek-V3](models/deepseek-v3.md) → [V4.1](models/deepseek-v41.md) | 視窗、啟用專家、壓縮快取與跨層讀取 |
| 深度與時間狀態 | [ALBERT](models/albert.md) → [Mamba](models/mamba.md) → [RWKV-7](models/rwkv-7.md) → [Nanbeige](models/nanbeige-42.md) → [Qwen4](models/qwen-4.md) | 沿層、沿時間，或對遮罩位置反覆預測 |

<table>
<tr>
<td width="50%"><a href="models/gpt-1.md"><img alt="GPT-1 Post-LN" src="diagrams/gpt-1.svg"></a></td>
<td width="50%"><a href="models/qwen-4.md"><img alt="Qwen4 混合架構" src="diagrams/qwen-4.svg"></a></td>
</tr>
<tr>
<td><a href="models/deepseek-v41.md"><img alt="DeepSeek 因果編碼器與解碼器" src="diagrams/deepseek-v41.svg"></a></td>
<td><a href="models/gpt-63-astra.md"><img alt="GPT-6.3 Astra 公開介面" src="diagrams/gpt-63-astra.svg"></a></td>
</tr>
</table>

`Q / KV` 指代表注意力分支，MLA 僅列 Q。`k / N + s` 表示路由選取數、候選池及共享專家。深度中的乘號為重複趟數，加號分隔不同堆疊。`—` 表示未列或不適用。

</details>

## 2018

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [GPT-1](models/gpt-1.md) | MHA | 12 | 12 / 12 | — | [文獻](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) · [程式](https://github.com/openai/finetune-transformer-lm/blob/master/train.py) | [圖](diagrams/gpt-1.svg) · [示範](examples/gpt-1.py) |
| [BERT Base · uncased](models/bert.md) | MHA | 12 | 12 / 12 | — | [文獻](https://arxiv.org/abs/1810.04805) · [程式](https://github.com/google-research/bert/blob/master/modeling.py) | [圖](diagrams/bert.svg) · [示範](examples/bert.py) |

## 2019

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [GPT-2 · small](models/gpt-2.md) | MHA | 12 | 12 / 12 | — | [文獻](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · [程式](https://github.com/openai/gpt-2/blob/master/src/model.py) | [圖](diagrams/gpt-2.svg) · [示範](examples/gpt-2.py) |
| [Transformer-XL · WT103](models/transformer-xl.md) | Segment memory | 18 | 16 / 16 | — | [文獻](https://arxiv.org/abs/1901.02860) · [程式](https://github.com/kimiyoung/transformer-xl) | [圖](diagrams/transformer-xl.svg) · [示範](examples/transformer-xl.py) |
| [RoBERTa Base](models/roberta.md) | MHA | 12 | 12 / 12 | — | [文獻](https://arxiv.org/abs/1907.11692) · [程式](https://github.com/facebookresearch/fairseq/blob/main/examples/roberta/README.md) | [圖](diagrams/roberta.svg) · [示範](examples/roberta.py) |
| [ALBERT Base v2](models/albert.md) | MHA | 1 × 12 | 12 / 12 | — | [文獻](https://arxiv.org/abs/1909.11942) · [程式](https://github.com/google-research/albert/blob/master/modeling.py) | [圖](diagrams/albert.svg) · [示範](examples/albert.py) |
| [DistilBERT · uncased](models/distilbert.md) | MHA | 6 | 12 / 12 | — | [文獻](https://arxiv.org/abs/1910.01108) · [程式](https://github.com/huggingface/transformers/blob/main/src/transformers/models/distilbert/modeling_distilbert.py) | [圖](diagrams/distilbert.svg) · [示範](examples/distilbert.py) |
| [T5 Base](models/t5.md) | MHA | 12 + 12 | 12 / 12 | — | [文獻](https://arxiv.org/abs/1910.10683) · [程式](https://github.com/google-research/text-to-text-transfer-transformer) | [圖](diagrams/t5.svg) · [示範](examples/t5.py) |
| [BART Large](models/bart.md) | MHA | 12 + 12 | 16 / 16 | — | [文獻](https://arxiv.org/abs/1910.13461) · [程式](https://github.com/facebookresearch/fairseq/blob/main/examples/bart/README.md) | [圖](diagrams/bart.svg) · [示範](examples/bart.py) |

## 2020

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [GPT-3 · 175B](models/gpt-3.md) | Alternating MHA | 96 | 96 / 96 | — | [文獻](https://arxiv.org/abs/2005.14165) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-3.svg) · [示範](examples/gpt-3.py) |

## 2021

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [Switch Base · 8 experts](models/switch.md) | MHA | 12 + 12 | 12 / 12 | 1 / 8 | [文獻](https://arxiv.org/abs/2101.03961) · [程式](https://github.com/tensorflow/mesh/blob/master/mesh_tensorflow/transformer/moe.py) | [圖](diagrams/switch.svg) · [示範](examples/switch.py) |
| [GPT-J · 6B](models/gpt-j.md) | MHA | 28 | 16 / 16 | — | [文獻](https://huggingface.co/EleutherAI/gpt-j-6b) · [程式](https://github.com/kingoflolz/mesh-transformer-jax) | [圖](diagrams/gpt-j.svg) · [示範](examples/gpt-j.py) |

## 2022

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [GPT-NeoX · 20B](models/gpt-neox.md) | MHA | 44 | 64 / 64 | — | [文獻](https://arxiv.org/abs/2204.06745) · [程式](https://github.com/EleutherAI/gpt-neox) | [圖](diagrams/gpt-neox.svg) · [示範](examples/gpt-neox.py) |
| [PaLM · 540B](models/palm.md) | MQA | 118 | 48 / 1 | — | [文獻](https://arxiv.org/abs/2204.02311) · [SDK](https://github.com/google-gemini/deprecated-generative-ai-python) | [圖](diagrams/palm.svg) · [示範](examples/palm.py) |
| [OPT · 6.7B](models/opt.md) | MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2205.01068) · [程式](https://github.com/facebookresearch/metaseq) | [圖](diagrams/opt.svg) · [示範](examples/opt.py) |
| [BLOOM · 176B](models/bloom.md) | MHA | 70 | 112 / 112 | — | [文獻](https://arxiv.org/abs/2211.05100) · [程式](https://github.com/bigscience-workshop/Megatron-DeepSpeed) | [圖](diagrams/bloom.svg) · [示範](examples/bloom.py) |
| [InstructGPT](models/instructgpt.md) | ◌ SFT / reward / PPO | — | — | — | [文獻](https://arxiv.org/abs/2203.02155) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/instructgpt.svg) · [示範](examples/instructgpt.py) |
| [GPT-3.5 · ChatGPT launch](models/gpt-35.md) | ◌ Dialogue with feedback | — | — | — | [文獻](https://openai.com/index/chatgpt/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-35.svg) · [示範](examples/gpt-35.py) |

## 2023

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [Pythia · 6.9B](models/pythia.md) | MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2304.01373) · [程式](https://github.com/EleutherAI/pythia) | [圖](diagrams/pythia.svg) · [示範](examples/pythia.py) |
| [LLaMA · 7B](models/llama.md) | MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2302.13971) · [程式](https://github.com/meta-llama/llama/blob/llama_v1/llama/model.py) | [圖](diagrams/llama.svg) · [示範](examples/llama.py) |
| [RWKV-4 · 430M](models/rwkv-4.md) | TimeMix | 24 | — | — | [文獻](https://arxiv.org/abs/2305.13048) · [程式](https://github.com/BlinkDL/RWKV-LM/blob/main/RWKV-v4/src/model.py) | [圖](diagrams/rwkv-4.svg) · [示範](examples/rwkv-4.py) |
| [Falcon · 7B](models/falcon.md) | MQA | 32 | 71 / 1 | — | [文獻](https://arxiv.org/abs/2311.16867) · [程式](https://huggingface.co/tiiuae/falcon-7b/blob/main/modeling_falcon.py) | [圖](diagrams/falcon.svg) · [示範](examples/falcon.py) |
| [Llama 2 · 70B](models/llama-2.md) | GQA | 80 | 64 / 8 | — | [文獻](https://arxiv.org/abs/2307.09288) · [程式](https://github.com/meta-llama/llama/blob/main/llama/model.py) | [圖](diagrams/llama-2.svg) · [示範](examples/llama-2.py) |
| [Qwen · 7B](models/qwen.md) | MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2309.16609) · [程式](https://huggingface.co/Qwen/Qwen-7B/blob/main/modeling_qwen.py) | [圖](diagrams/qwen.svg) · [示範](examples/qwen.py) |
| [Mistral · 7B v0.1](models/mistral.md) | Sliding GQA | 32 | 32 / 8 | — | [文獻](https://arxiv.org/abs/2310.06825) · [程式](https://github.com/mistralai/mistral-inference) | [圖](diagrams/mistral.svg) · [示範](examples/mistral.py) |
| [LLaVA 1.5 · 7B](models/llava-15.md) | MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2310.03744) · [程式](https://github.com/haotian-liu/LLaVA) | [圖](diagrams/llava-15.svg) · [示範](examples/llava-15.py) |
| [Yi · 34B](models/yi.md) | GQA | 60 | 56 / 8 | — | [文獻](https://arxiv.org/abs/2403.04652) · [程式](https://github.com/01-ai/Yi) | [圖](diagrams/yi.svg) · [示範](examples/yi.py) |
| [DeepSeek LLM · 7B](models/deepseek-llm.md) | MHA | 30 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2401.02954) · [程式](https://github.com/deepseek-ai/DeepSeek-LLM) | [圖](diagrams/deepseek-llm.svg) · [示範](examples/deepseek-llm.py) |
| [Mixtral · 8×7B](models/mixtral.md) | GQA | 32 | 32 / 8 | 2 / 8 | [文獻](https://arxiv.org/abs/2401.04088) · [程式](https://github.com/mistralai/mistral-inference) | [圖](diagrams/mixtral.svg) · [示範](examples/mixtral.py) |
| [Mamba · 2.8B](models/mamba.md) | Selective SSM | 64 | — | — | [文獻](https://arxiv.org/abs/2312.00752) · [程式](https://github.com/state-spaces/mamba/blob/main/mamba_ssm/modules/mamba_simple.py) | [圖](diagrams/mamba.svg) · [示範](examples/mamba.py) |
| [GPT-4](models/gpt-4.md) | ◌ Multimodal Transformer | — | — | — | [文獻](https://arxiv.org/abs/2303.08774) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-4.svg) · [示範](examples/gpt-4.py) |
| [GPT-4 Turbo](models/gpt-4-turbo.md) | ◌ Long-context API | — | — | — | [文獻](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-4-turbo.svg) · [示範](examples/gpt-4-turbo.py) |
| [Claude 1](models/claude.md) | ◌ Conversational assistant | — | — | — | [文獻](https://www.anthropic.com/news/introducing-claude) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude.svg) · [示範](examples/claude.py) |
| [Claude 2](models/claude-2.md) | ◌ Document analysis | — | — | — | [文獻](https://www-cdn.anthropic.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226/Model-Card-Claude2.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-2.svg) · [示範](examples/claude-2.py) |
| [Gemini 1.0 Pro](models/gemini-1.md) | ◌ Native multimodal family | — | — | — | [文獻](https://arxiv.org/abs/2312.11805) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-1.svg) · [示範](examples/gemini-1.py) |

## 2024

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [DeepSeekMoE · 16B](models/deepseek-moe.md) | MHA | 28 | 16 / 16 | 6 / 64 + 2 | [文獻](https://arxiv.org/abs/2401.06066) · [程式](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/blob/main/modeling_deepseek.py) | [圖](diagrams/deepseek-moe.svg) · [示範](examples/deepseek-moe.py) |
| [Qwen1.5 · 7B](models/qwen-15.md) | MHA | 32 | 32 / 32 | — | [文獻](https://qwenlm.github.io/blog/qwen1.5/) · [程式](https://github.com/QwenLM/Qwen3) | [圖](diagrams/qwen-15.svg) · [示範](examples/qwen-15.py) |
| [Gemma · 7B](models/gemma.md) | MHA | 28 | 16 / 16 | — | [文獻](https://arxiv.org/abs/2403.08295) · [程式](https://github.com/google-deepmind/gemma) | [圖](diagrams/gemma.svg) · [示範](examples/gemma.py) |
| [Grok-1 · 314B](models/grok-1.md) | GQA | 64 | 48 / 8 | 2 / 8 | [文獻](https://x.ai/news/grok-os) · [程式](https://github.com/xai-org/grok-1/blob/main/model.py) | [圖](diagrams/grok-1.svg) · [示範](examples/grok-1.py) |
| [Jamba · v0.1](models/jamba.md) | Mamba / GQA | 32 | 32 / 8 | 2 / 16 | [文獻](https://arxiv.org/abs/2403.19887) · [程式](https://huggingface.co/ai21labs/Jamba-v0.1/blob/main/modeling_jamba.py) | [圖](diagrams/jamba.svg) · [示範](examples/jamba.py) |
| [Llama 3 · 8B](models/llama-3.md) | GQA | 32 | 32 / 8 | — | [文獻](https://huggingface.co/meta-llama/Meta-Llama-3-8B) · [程式](https://github.com/meta-llama/llama3/blob/main/llama/model.py) | [圖](diagrams/llama-3.svg) · [示範](examples/llama-3.py) |
| [Phi-3 Mini · 4K](models/phi-3.md) | MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2404.14219) · [程式](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/blob/main/modeling_phi3.py) | [圖](diagrams/phi-3.svg) · [示範](examples/phi-3.py) |
| [DeepSeek-V2](models/deepseek-v2.md) | MLA | 60 | 128 Q | 6 / 160 + 2 | [文獻](https://arxiv.org/abs/2405.04434) · [程式](https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/main/modeling_deepseek.py) | [圖](diagrams/deepseek-v2.svg) · [示範](examples/deepseek-v2.py) |
| [Mamba-2 · 2.7B](models/mamba-2.md) | SSD mixer | 64 | — | — | [文獻](https://arxiv.org/abs/2405.21060) · [程式](https://github.com/state-spaces/mamba/blob/main/mamba_ssm/modules/mamba2.py) | [圖](diagrams/mamba-2.svg) · [示範](examples/mamba-2.py) |
| [Qwen2 · 7B](models/qwen-2.md) | GQA | 28 | 28 / 4 | — | [文獻](https://arxiv.org/abs/2407.10671) · [程式](https://github.com/QwenLM/Qwen3) | [圖](diagrams/qwen-2.svg) · [示範](examples/qwen-2.py) |
| [Gemma 2 · 9B](models/gemma-2.md) | Alternating GQA | 42 | 16 / 8 | — | [文獻](https://arxiv.org/abs/2408.00118) · [程式](https://github.com/google-deepmind/gemma) | [圖](diagrams/gemma-2.svg) · [示範](examples/gemma-2.py) |
| [Llama 3.1 · 8B](models/llama-31.md) | GQA | 32 | 32 / 8 | — | [文獻](https://arxiv.org/abs/2407.21783) · [程式](https://github.com/meta-llama/llama-models/blob/main/models/llama3/model.py) | [圖](diagrams/llama-31.svg) · [示範](examples/llama-31.py) |
| [Qwen2.5 · 7B](models/qwen-25.md) | GQA | 28 | 28 / 4 | — | [文獻](https://arxiv.org/abs/2412.15115) · [程式](https://github.com/QwenLM/Qwen3) | [圖](diagrams/qwen-25.svg) · [示範](examples/qwen-25.py) |
| [OLMo 2 · 7B](models/olmo-2.md) | QK-norm MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2501.00656) · [程式](https://github.com/allenai/OLMo) | [圖](diagrams/olmo-2.svg) · [示範](examples/olmo-2.py) |
| [Llama 3.3 · 70B Instruct](models/llama-33.md) | GQA | 80 | 64 / 8 | — | [文獻](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [程式](https://github.com/meta-llama/llama-models/blob/main/models/llama3/model.py) | [圖](diagrams/llama-33.svg) · [示範](examples/llama-33.py) |
| [Phi-4 · 14B](models/phi-4.md) | GQA | 40 | 40 / 10 | — | [文獻](https://arxiv.org/abs/2412.08905) · [程式](https://github.com/microsoft/PhiCookBook) | [圖](diagrams/phi-4.svg) · [示範](examples/phi-4.py) |
| [DeepSeek-V3](models/deepseek-v3.md) | MLA | 61 | 128 Q | 8 / 256 + 1 | [文獻](https://arxiv.org/abs/2412.19437) · [程式](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py) | [圖](diagrams/deepseek-v3.svg) · [示範](examples/deepseek-v3.py) |
| [GPT-4o](models/gpt-4o.md) | ◌ Native multimodal model | — | — | — | [文獻](https://arxiv.org/abs/2410.21276) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-4o.svg) · [示範](examples/gpt-4o.py) |
| [OpenAI o1](models/o1.md) | ◌ Inference-time reasoning | — | — | — | [文獻](https://arxiv.org/abs/2412.16720) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/o1.svg) · [示範](examples/o1.py) |
| [Claude 3 Opus](models/claude-3.md) | ◌ Visual document reading | — | — | — | [文獻](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-3.svg) · [示範](examples/claude-3.py) |
| [Claude 3.5 Sonnet](models/claude-35.md) | ◌ Code and visual iteration | — | — | — | [文獻](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-35.svg) · [示範](examples/claude-35.py) |
| [Gemini 1.5 Pro](models/gemini-15.md) | ◌ MoE · public description | — | — | — | [文獻](https://arxiv.org/abs/2403.05530) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-15.svg) · [示範](examples/gemini-15.py) |
| [Grok-2 Beta](models/grok-2.md) | ◌ Assistant response | — | — | — | [文獻](https://x.ai/news/grok-2) · [SDK](https://github.com/xai-org/xai-sdk-python) | [圖](diagrams/grok-2.svg) · [示範](examples/grok-2.py) |
| [Gemini 2.0 Flash](models/gemini-2.md) | ◌ Native tool use | — | — | — | [文獻](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-2.svg) · [示範](examples/gemini-2.py) |

## 2025

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [DeepSeek-R1](models/deepseek-r1.md) | MLA | 61 | 128 Q | 8 / 256 + 1 | [文獻](https://arxiv.org/abs/2501.12948) · [程式](https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/main/modeling_deepseek.py) | [圖](diagrams/deepseek-r1.svg) · [示範](examples/deepseek-r1.py) |
| [LLaDA · 8B Base](models/llada.md) | Bidirectional MHA | 32 | 32 / 32 | — | [文獻](https://arxiv.org/abs/2502.09992) · [程式](https://github.com/ML-GSAI/LLaDA) | [圖](diagrams/llada.svg) · [示範](examples/llada.py) |
| [RWKV-7 · Goose 0.1B](models/rwkv-7.md) | Matrix state | 12 | — | — | [文獻](https://arxiv.org/abs/2503.14456) · [程式](https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF/blob/main/modeling_rwkv7.py) | [圖](diagrams/rwkv-7.svg) · [示範](examples/rwkv-7.py) |
| [Gemma 3 · 4B IT](models/gemma-3.md) | Local / global GQA | 34 | 8 / 4 | — | [文獻](https://arxiv.org/abs/2503.19786) · [程式](https://github.com/google-deepmind/gemma) | [圖](diagrams/gemma-3.svg) · [示範](examples/gemma-3.py) |
| [Llama 4 Scout · 17B-16E](models/llama-4.md) | Chunk / global GQA | 48 | 40 / 8 | 1 / 16 + 1 | [文獻](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E) · [程式](https://github.com/meta-llama/llama-models/blob/main/models/llama4/model.py) | [圖](diagrams/llama-4.svg) · [示範](examples/llama-4.py) |
| [Qwen3 · 8B](models/qwen-3.md) | QK-norm GQA | 36 | 32 / 8 | — | [文獻](https://arxiv.org/abs/2505.09388) · [程式](https://github.com/QwenLM/Qwen3) | [圖](diagrams/qwen-3.svg) · [示範](examples/qwen-3.py) |
| [Qwen3 · 235B-A22B](models/qwen-3-moe.md) | QK-norm GQA | 94 | 64 / 4 | 8 / 128 | [文獻](https://arxiv.org/abs/2505.09388) · [程式](https://github.com/QwenLM/Qwen3) | [圖](diagrams/qwen-3-moe.svg) · [示範](examples/qwen-3-moe.py) |
| [ERNIE 4.5 · 21B-A3B](models/ernie-45.md) | GQA | 28 | 20 / 4 | 6 / 64 + 2 | [文獻](https://github.com/PaddlePaddle/ERNIE/blob/release/v1.5/docs/ERNIE_4_5_Technical_Report.pdf) · [程式](https://github.com/PaddlePaddle/ERNIE) | [圖](diagrams/ernie-45.svg) · [示範](examples/ernie-45.py) |
| [Kimi K2 · Base](models/kimi-k2.md) | MLA | 61 | 64 Q | 8 / 384 + 1 | [文獻](https://arxiv.org/abs/2507.20534) · [程式](https://huggingface.co/moonshotai/Kimi-K2-Base/blob/main/modeling_deepseek.py) | [圖](diagrams/kimi-k2.svg) · [示範](examples/kimi-k2.py) |
| [SmolLM3 · 3B](models/smollm-3.md) | GQA | 36 | 16 / 4 | — | [文獻](https://huggingface.co/blog/smollm3) · [程式](https://github.com/huggingface/smollm) | [圖](diagrams/smollm-3.svg) · [示範](examples/smollm-3.py) |
| [LFM2 · 1.2B](models/lfm-2.md) | ShortConv / GQA | 16 | 32 / 8 | — | [文獻](https://arxiv.org/abs/2511.23404) · [程式](https://github.com/Liquid4All/liquid-finetune) | [圖](diagrams/lfm-2.svg) · [示範](examples/lfm-2.py) |
| [GLM-4.5](models/glm-45.md) | GQA | 92 | 96 / 8 | 8 / 160 + 1 | [文獻](https://arxiv.org/abs/2508.06471) · [程式](https://github.com/zai-org/GLM-4.5) | [圖](diagrams/glm-45.svg) · [示範](examples/glm-45.py) |
| [gpt-oss · 20B](models/gpt-oss-20b.md) | Local / global GQA | 24 | 64 / 8 | 4 / 32 | [文獻](https://arxiv.org/abs/2508.10925) · [程式](https://github.com/openai/gpt-oss/blob/main/gpt_oss/torch/model.py) | [圖](diagrams/gpt-oss-20b.svg) · [示範](examples/gpt-oss-20b.py) |
| [gpt-oss · 120B](models/gpt-oss-120b.md) | Local / global GQA | 36 | 64 / 8 | 4 / 128 | [文獻](https://arxiv.org/abs/2508.10925) · [程式](https://github.com/openai/gpt-oss/blob/main/gpt_oss/torch/model.py) | [圖](diagrams/gpt-oss-120b.svg) · [示範](examples/gpt-oss-120b.py) |
| [DeepSeek-V3.1](models/deepseek-v31.md) | MLA | 61 | 128 Q | 8 / 256 + 1 | [文獻](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) · [程式](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py) | [圖](diagrams/deepseek-v31.svg) · [示範](examples/deepseek-v31.py) |
| [Seed-OSS · 36B Base](models/seed-oss.md) | GQA | 64 | 80 / 8 | — | [文獻](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base) · [程式](https://github.com/ByteDance-Seed/seed-oss) | [圖](diagrams/seed-oss.svg) · [示範](examples/seed-oss.py) |
| [Qwen3-Next · 80B-A3B](models/qwen-3-next.md) | Gated DeltaNet / GQA | 48 | 16 / 2 | 10 / 512 + 1 | [文獻](https://qwen.ai/blog?id=qwen3-next) · [程式](https://github.com/QwenLM/Qwen3.8) | [圖](diagrams/qwen-3-next.svg) · [示範](examples/qwen-3-next.py) |
| [Qwen3-VL · 8B Instruct](models/qwen-3-vl.md) | QK-norm GQA | 36 | 32 / 8 | — | [文獻](https://arxiv.org/abs/2511.21631) · [程式](https://github.com/QwenLM/Qwen3-VL) | [圖](diagrams/qwen-3-vl.svg) · [示範](examples/qwen-3-vl.py) |
| [MiniMax M2](models/minimax-m2.md) | GQA | 62 | 48 / 8 | 8 / 256 | [文獻](https://www.minimax.io/news/minimax-m2) · [程式](https://github.com/MiniMax-AI/MiniMax-M2) | [圖](diagrams/minimax-m2.svg) · [示範](examples/minimax-m2.py) |
| [Kimi Linear · 48B-A3B](models/kimi-linear.md) | KDA / MLA | 27 | 32 Q | 8 / 256 + 1 | [文獻](https://arxiv.org/abs/2510.26692) · [程式](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct/blob/main/modeling_kimi.py) | [圖](diagrams/kimi-linear.svg) · [示範](examples/kimi-linear.py) |
| [DeepSeek-V3.2](models/deepseek-v32.md) | DSA + MLA | 61 | 128 Q | 8 / 256 + 1 | [文獻](https://arxiv.org/abs/2512.02556) · [程式](https://huggingface.co/deepseek-ai/DeepSeek-V3.2/blob/main/inference/model.py) | [圖](diagrams/deepseek-v32.svg) · [示範](examples/deepseek-v32.py) |
| [Mistral Large 3 · 675B](models/mistral-large-3.md) | MLA | 61 | 128 Q | 4 / 128 + 1 | [文獻](https://legal.mistral.ai/documents/Mistral%20Large%203%20-%20Technical%20Documentation%20for%20Downstream%20Providers.pdf) · [程式](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512) | [圖](diagrams/mistral-large-3.svg) · [示範](examples/mistral-large-3.py) |
| [Nemotron 3 Nano · 30B-A3B](models/nemotron-3-nano.md) | Mamba-2 / GQA | 52 | 32 / 2 | 6 / 128 + 1 | [文獻](https://arxiv.org/abs/2512.20848) · [程式](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/main/modeling_nemotron_h.py) | [圖](diagrams/nemotron-3-nano.svg) · [示範](examples/nemotron-3-nano.py) |
| [OpenAI o3-mini](models/o3-mini.md) | ◌ Selectable effort | — | — | — | [文獻](https://openai.com/index/o3-mini-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/o3-mini.svg) · [示範](examples/o3-mini.py) |
| [GPT-4.5](models/gpt-45.md) | ◌ Broad pretraining | — | — | — | [文獻](https://openai.com/index/gpt-4-5-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-45.svg) · [示範](examples/gpt-45.py) |
| [GPT-4.1](models/gpt-41.md) | ◌ Long-context coding | — | — | — | [文獻](https://openai.com/index/gpt-4-1/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-41.svg) · [示範](examples/gpt-41.py) |
| [OpenAI o3](models/o3.md) | ◌ Reasoning with tools | — | — | — | [文獻](https://openai.com/index/o3-o4-mini-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/o3.svg) · [示範](examples/o3.py) |
| [OpenAI o4-mini](models/o4-mini.md) | ◌ Compact visual reasoning | — | — | — | [文獻](https://openai.com/index/o3-o4-mini-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/o4-mini.svg) · [示範](examples/o4-mini.py) |
| [GPT-5 · ChatGPT system](models/gpt-5.md) | ◌ Fast / thinking router | — | — | — | [文獻](https://openai.com/index/gpt-5-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-5.svg) · [示範](examples/gpt-5.py) |
| [GPT-5.1](models/gpt-51.md) | ◌ Instant and Thinking | — | — | — | [文獻](https://openai.com/index/gpt-5-system-card-addendum-gpt-5-1/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-51.svg) · [示範](examples/gpt-51.py) |
| [GPT-5.2](models/gpt-52.md) | ◌ Professional artifacts | — | — | — | [文獻](https://openai.com/index/gpt-5-system-card-update-gpt-5-2/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-52.svg) · [示範](examples/gpt-52.py) |
| [Claude 3.7 Sonnet](models/claude-37.md) | ◌ Extended thinking | — | — | — | [文獻](https://assets.claude.com/9ff93dfa8f445c932415d335c88852ef47f1201e.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-37.svg) · [示範](examples/claude-37.py) |
| [Grok 3 Beta](models/grok-3.md) | ◌ Reasoning modes | — | — | — | [文獻](https://x.ai/news/grok-3) · [SDK](https://github.com/xai-org/xai-sdk-python) | [圖](diagrams/grok-3.svg) · [示範](examples/grok-3.py) |
| [Gemini 2.5 Pro](models/gemini-25.md) | ◌ Thinking model | — | — | — | [文獻](https://arxiv.org/abs/2507.06261) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-25.svg) · [示範](examples/gemini-25.py) |
| [Claude Opus 4](models/claude-4.md) | ◌ Interleaved tool calls | — | — | — | [文獻](https://assets.claude.com/07b2a3f9902ee19fe39a36ca638e5ae987bc64dd.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-4.svg) · [示範](examples/claude-4.py) |
| [Grok 4](models/grok-4.md) | ◌ Search and computation | — | — | — | [文獻](https://spacexsi.com/safety/model-cards/grok-4) · [SDK](https://github.com/xai-org/xai-sdk-python) | [圖](diagrams/grok-4.svg) · [示範](examples/grok-4.py) |
| [Claude Sonnet 4.5](models/claude-45.md) | ◌ Long coding sessions | — | — | — | [文獻](https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-45.svg) · [示範](examples/claude-45.py) |
| [Gemini 3 Pro](models/gemini-3.md) | ◌ Cross-modal reasoning | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-3-pro/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-3.svg) · [示範](examples/gemini-3.py) |

## 2026

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 官方來源 | 本專案 |
|---|---|---:|---:|---:|---|---|
| [Kimi K2.5](models/kimi-k25.md) | MLA | 61 | 64 Q | 8 / 384 + 1 | [文獻](https://arxiv.org/abs/2602.02276) · [程式](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/modeling_kimi_k25.py) | [圖](diagrams/kimi-k25.svg) · [示範](examples/kimi-k25.py) |
| [Nanbeige 4.1 · 3B](models/nanbeige-41.md) | GQA | 32 | 20 / 4 | — | [文獻](https://arxiv.org/abs/2602.13367) · [程式](https://huggingface.co/Nanbeige/Nanbeige4.1-3B#quickstart) | [圖](diagrams/nanbeige-41.svg) · [示範](examples/nanbeige-41.py) |
| [Qwen3.5 · 35B-A3B](models/qwen-35.md) | Gated DeltaNet / GQA | 40 | 16 / 2 | 8 / 256 + 1 | [文獻](https://qwen.ai/blog?id=qwen3.5) · [程式](https://github.com/QwenLM/Qwen3.8) | [圖](diagrams/qwen-35.svg) · [示範](examples/qwen-35.py) |
| [Gemma 4 · 31B IT](models/gemma-4.md) | Local / global GQA | 60 | 32 / 16 | — | [文獻](https://arxiv.org/abs/2607.02770) · [程式](https://github.com/google-deepmind/gemma) | [圖](diagrams/gemma-4.svg) · [示範](examples/gemma-4.py) |
| [Gemma 4 · 26B-A4B](models/gemma-4-moe.md) | Local / global GQA | 30 | 16 / 8 | 8 / 128 | [文獻](https://arxiv.org/abs/2607.02770) · [程式](https://github.com/google-deepmind/gemma) | [圖](diagrams/gemma-4-moe.svg) · [示範](examples/gemma-4-moe.py) |
| [Qwen3.6 · 35B-A3B](models/qwen-36.md) | Gated DeltaNet / GQA | 40 | 16 / 2 | 8 / 256 + 1 | [文獻](https://qwen.ai/blog?id=qwen3.6-35b-a3b) · [程式](https://github.com/QwenLM/Qwen3.8) | [圖](diagrams/qwen-36.svg) · [示範](examples/qwen-36.py) |
| [DeepSeek-V4 Pro](models/deepseek-v4.md) | CSA / HCA | 61 | 128 Q | 6 / 384 + 1 | [文獻](https://arxiv.org/abs/2606.19348) · [程式](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/inference/model.py) | [圖](diagrams/deepseek-v4.svg) · [示範](examples/deepseek-v4.py) |
| [MiniMax M3](models/minimax-m3.md) | Block-sparse GQA | 60 | 64 / 4 | 4 / 128 + 1 | [文獻](https://arxiv.org/abs/2606.13392) · [程式](https://github.com/MiniMax-AI/MSA) | [圖](diagrams/minimax-m3.svg) · [示範](examples/minimax-m3.py) |
| [Nanbeige 4.2 · 3B](models/nanbeige-42.md) | GQA | 22 × 2 | 48 / 8 | — | [文獻](https://arxiv.org/abs/2607.22083) · [程式](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) | [圖](diagrams/nanbeige-42.svg) · [示範](examples/nanbeige-42.py) |
| [Mistral Large 4 · 1T-A52B](models/mistral-large-4.md) | DSA + MLA | 72 | 64 Q | 4 / 128 + 1 | [文獻](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf) · [程式](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B#vllm-recommended) | [圖](diagrams/mistral-large-4.svg) · [示範](examples/mistral-large-4.py) |
| [GLM-5.3](models/glm-53.md) | DSA + MLA | 78 | 64 Q | 8 / 256 + 1 | [文獻](https://z.ai/blog/glm-5.3) · [程式](https://github.com/zai-org/GLM-5) | [圖](diagrams/glm-53.svg) · [示範](examples/glm-53.py) |
| [Qwen3.8 Flash Next](models/qwen-38.md) | DeltaNet / QSA | 48 | 24 / 2 | 10 / 512 + 1 | [文獻](https://github.com/QwenLM/Qwen4/blob/main/tech_report.pdf) · [程式](https://github.com/QwenLM/Qwen4) | [圖](diagrams/qwen-38.svg) · [示範](examples/qwen-38.py) |
| [Kimi K3](models/kimi-k3.md) | KDA / gated MLA | 93 | 96 Q | 16 / 896 + 2 | [文獻](https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf) · [程式](https://huggingface.co/moonshotai/Kimi-K3/blob/main/modeling_kimi_k3.py) | [圖](diagrams/kimi-k3.svg) · [示範](examples/kimi-k3.py) |
| [Muse Spark Open · 816B](models/muse-spark-open.md) | Gated GQA | 62 | 128 / 16 | 8 / 256 | [文獻](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) · [程式](https://github.com/meta-models/meta-oss-cookbook/blob/main/muse-spark/quickstart/README.md) | [圖](diagrams/muse-spark-open.svg) · [示範](examples/muse-spark-open.py) |
| [GLM-5.4](models/glm-54.md) | DSA + MLA | 26 + 28 × 2 + 24 | 64 Q | 8 / 256 + 1 | [文獻](https://z.ai/blog/glm-5.4) · [程式](https://github.com/zai-org/GLM-5) | [圖](diagrams/glm-54.svg) · [示範](examples/glm-54.py) |
| [Kimi K3.1 Pro](models/kimi-k31.md) | KDA / gated DSA | 93 | 96 Q | 16 / 896 + 2 | [文獻](https://www.kimi.com/en/blog/kimi-k3-1-pro) · [程式](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/encoding_k3.py) | [圖](diagrams/kimi-k31.svg) · [示範](examples/kimi-k31.py) |
| [Qwen4 · 35B-A3B](models/qwen-4.md) | DeltaNet / QSA | 40 | 16 / 2 | 8 / 256 + 1 | [文獻](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [程式](https://github.com/QwenLM/Qwen4) | [圖](diagrams/qwen-4.svg) · [示範](examples/qwen-4.py) |
| [DeepSeek-V4.1 Flash 1214](models/deepseek-v41.md) | CSA2 + shared KV | 40 | 64 Q | 6 / 384 + 1 | [文獻](https://arxiv.org/abs/2609.19969) · [程式](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/inference/model.py) | [圖](diagrams/deepseek-v41.svg) · [示範](examples/deepseek-v41.py) |
| [MiniMax M3.1 Flash](models/minimax-m31.md) | Block-sparse GQA | 60 | 64 / 4 | 4 / 128 + 1 | [文獻](https://www.minimax.io/blog/minimax-m31f) · [程式](https://github.com/MiniMax-AI/MSA) | [圖](diagrams/minimax-m31.svg) · [示範](examples/minimax-m31.py) |
| [Mistral 5 Nano Preview](models/mistral-5-nano.md) | DSA + MQA | 72 | 16 / 1 | 10 / 512 + 1 | [文獻](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · [程式](https://github.com/mistral/Mistral5-NemoChonk-Preview) | [圖](diagrams/mistral-5-nano.svg) · [示範](examples/mistral-5-nano.py) |
| [Mistral 5 Flash Preview](models/mistral-5-flash.md) | DSA + MQA | 92 | 32 / 1 | 10 / 512 + 1 | [文獻](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) · [程式](https://github.com/mistral/Mistral5-NemoChonk-Preview) | [圖](diagrams/mistral-5-flash.svg) · [示範](examples/mistral-5-flash.py) |
| [GLM-5](models/glm-5.md) | DSA + MLA | 78 | 64 Q | 8 / 256 + 1 | [文獻](https://arxiv.org/abs/2602.15763) · [程式](https://github.com/zai-org/GLM-5) | [圖](diagrams/glm-5.svg) · [示範](examples/glm-5.py) |
| [DeepSeek-V4 Flash](models/deepseek-v4-flash.md) | CSA / HCA | 43 | 64 Q | 6 / 256 + 1 | [文獻](https://arxiv.org/abs/2606.19348) · [程式](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash/blob/main/inference/model.py) | [圖](diagrams/deepseek-v4-flash.svg) · [示範](examples/deepseek-v4-flash.py) |
| [GPT-5.3 Codex](models/gpt-53-codex.md) | ◌ Agentic software work | — | — | — | [文獻](https://openai.com/index/gpt-5-3-codex-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-53-codex.svg) · [示範](examples/gpt-53-codex.py) |
| [GPT-5.3 Instant](models/gpt-53.md) | ◌ Conversational answers | — | — | — | [文獻](https://openai.com/index/gpt-5-3-instant-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-53.svg) · [示範](examples/gpt-53.py) |
| [GPT-5.4](models/gpt-54.md) | ◌ Computer use | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-5-4-thinking) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-54.svg) · [示範](examples/gpt-54.py) |
| [GPT-5.5](models/gpt-55.md) | ◌ Multi-step delegation | — | — | — | [文獻](https://openai.com/index/gpt-5-5-system-card/) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-55.svg) · [示範](examples/gpt-55.py) |
| [GPT-5.6 Sol](models/gpt-56.md) | ◌ Sol flagship tier | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-5-6) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-56.svg) · [示範](examples/gpt-56.py) |
| [GPT-6 Astra](models/gpt-6.md) | ◌ Cross-window work | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-astra) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-6.svg) · [示範](examples/gpt-6.py) |
| [GPT-6 Sol](models/gpt-6-sol.md) | ◌ Balanced agent workflows | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-october) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-6-sol.svg) · [示範](examples/gpt-6-sol.py) |
| [GPT-6 Luna](models/gpt-6-luna.md) | ◌ High-volume work | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-october) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-6-luna.svg) · [示範](examples/gpt-6-luna.py) |
| [GPT-6.1 Sol](models/gpt-61-sol.md) | ◌ Cached context | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-1-sol) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-61-sol.svg) · [示範](examples/gpt-61-sol.py) |
| [GPT-6.1 Terra](models/gpt-61-terra.md) | ◌ Visual interaction | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-1-terra) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-61-terra.svg) · [示範](examples/gpt-61-terra.py) |
| [GPT-6.2 Astra](models/gpt-62.md) | ◌ Document and code edits | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-62.svg) · [示範](examples/gpt-62.py) |
| [GPT-6.2 Sol](models/gpt-62-sol.md) | ◌ Coordinated tool use | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-62-sol.svg) · [示範](examples/gpt-62-sol.py) |
| [GPT-6.3 Astra](models/gpt-63-astra.md) | ◌ Persistent reasoning option | — | — | — | [文獻](https://deploymentsafety.openai.com/gpt-6-3-astra) · [SDK](https://github.com/openai/openai-python) | [圖](diagrams/gpt-63-astra.svg) · [示範](examples/gpt-63-astra.py) |
| [Claude Opus 4.6](models/claude-46.md) | ◌ Long-context agent | — | — | — | [文獻](https://assets.claude.com/0dd865075ad3132672ee0ab40b05a53f14cf5288.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-46.svg) · [示範](examples/claude-46.py) |
| [Gemini 3.1 Pro](models/gemini-31.md) | ◌ Complex reasoning | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-3-1-pro/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-31.svg) · [示範](examples/gemini-31.py) |
| [Claude Opus 4.7](models/claude-47.md) | ◌ High-resolution vision | — | — | — | [文獻](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-47.svg) · [示範](examples/claude-47.py) |
| [Claude Opus 4.8](models/claude-48.md) | ◌ Agentic engineering | — | — | — | [文獻](https://assets.claude.com/0f0c97ad20d8005706296bd92aa1c27c6b2f4f61.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-48.svg) · [示範](examples/claude-48.py) |
| [Gemini 3.5 Flash](models/gemini-35.md) | ◌ Action-oriented workflows | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-3-5-flash/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-35.svg) · [示範](examples/gemini-35.py) |
| [Claude Fable 5](models/claude-fable-5.md) | ◌ Extended agent work | — | — | — | [文獻](https://assets.claude.com/2f9323abbcc4abe219577539efe19a623c9ca2bd.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-fable-5.svg) · [示範](examples/claude-fable-5.py) |
| [Claude Opus 5](models/claude-5.md) | ◌ Long-running tasks | — | — | — | [文獻](https://assets.claude.com/b514064af1408018e64b1ad24e7d5e75850b4ffd.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-5.svg) · [示範](examples/claude-5.py) |
| [Gemini 3.8 Flash](models/gemini-38.md) | ◌ High-throughput coding | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-3-8-flash/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-38.svg) · [示範](examples/gemini-38.py) |
| [Claude Opus 5.5](models/claude-55.md) | ◌ Research and coding | — | — | — | [文獻](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-55.svg) · [示範](examples/claude-55.py) |
| [Gemini 4 Argon](models/gemini-4-argon.md) | ◌ Historical model ID | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-4-argon/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-4-argon.svg) · [示範](examples/gemini-4-argon.py) |
| [Claude Fable 5.2](models/claude-fable-52.md) | ◌ High-effort reasoning | — | — | — | [文獻](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-fable-52.svg) · [示範](examples/claude-fable-52.py) |
| [Gemini 4 Carbon](models/gemini-4-carbon.md) | ◌ Multimodal reasoning | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-4-carbon/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-4-carbon.svg) · [示範](examples/gemini-4-carbon.py) |
| [Gemini 4 Neon](models/gemini-4-neon.md) | ◌ Fast task completion | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-4-neon/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-4-neon.svg) · [示範](examples/gemini-4-neon.py) |
| [Gemini 4 Live](models/gemini-4-live.md) | ◌ Real-time interaction | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-4-audio) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-4-live.svg) · [示範](examples/gemini-4-live.py) |
| [Grok 4.7](models/grok-47.md) | ◌ Agent tools | — | — | — | [文獻](https://spacexsi.com/safety/model-cards/grok-4-7) · [SDK](https://github.com/xai-org/xai-sdk-python) | [圖](diagrams/grok-47.svg) · [示範](examples/grok-47.py) |
| [Claude Opus 5.6](models/claude-opus-56.md) | ◌ Spatial reasoning | — | — | — | [文獻](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-opus-56.svg) · [示範](examples/claude-opus-56.py) |
| [Claude Sonnet 5.6](models/claude-sonnet-56.md) | ◌ High-volume analysis | — | — | — | [文獻](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-sonnet-56.svg) · [示範](examples/claude-sonnet-56.py) |
| [Gemini Helium](models/gemini-helium.md) | ◌ High-volume inference | — | — | — | [文獻](https://deepmind.google/models/model-cards/gemini-helium/) · [SDK](https://github.com/googleapis/python-genai) | [圖](diagrams/gemini-helium.svg) · [示範](examples/gemini-helium.py) |
| [Claude Haiku 5.5](models/claude-haiku-55.md) | ◌ Classification and routing | — | — | — | [文獻](https://www.anthropic.com/claude-haiku-5-5-system-card) · [SDK](https://github.com/anthropics/anthropic-sdk-python) | [圖](diagrams/claude-haiku-55.svg) · [示範](examples/claude-haiku-55.py) |
