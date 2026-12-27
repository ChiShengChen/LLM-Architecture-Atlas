# LLM Architecture Atlas

**從 GPT-1 到 2026 年的語言模型架構圖鑑**　·　繁體中文導讀　·　English diagrams　·　CPU Python

為什麼有些 3B 模型只存 22 層，卻會執行 44 次？為什麼比較大的模型反而需要較小的 KV 快取？這裡把每個模型的資料流、設計取捨、原始依據和能跑的實驗放在一起。

[官方論文與程式總表](docs/official.md)　·　[閱讀比較與推導](docs/survey.md)　·　[規格與限制](docs/method.md)　·　[比較表 CSV](data/comparison.csv)　·　[結構化資料](data/models.json)

### 實務篇｜從架構讀到部署

**[跨分冊工作台](practice/README.md)**　·　[架構演化與數學](practice/architecture.md)　·　[訓練與推論成本](practice/training.md)　·　[270 筆分類 CSV](practice/crosswalk.csv)　·　[下載離線計算器](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/practice/Atlas-Lab.html)

**[真實權重與實驗協定](bench/README.md)**　·　[EEG 校正曲線與跨域比較](bench/eeg.md)　·　[失敗案例與洩漏](bench/failures.md)　·　[結果與配對區間](bench/tables.md)　·　[來源及資料重疊](bench/sources.md)

### 研究篇｜額外資料、計算量和模型選擇

**[公開排行榜](leaderboard/README.md)**　·　[下載互動版 HTML](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/leaderboard/Atlas-Rank.html)　·　[成績 CSV](leaderboard/scores.csv)　·　[收錄與更新](leaderboard/CONTRIBUTING.md)

同一批 IV-2a 測試試次，[跨人零校正](leaderboard/README.md#bnci-zero)和[本人前一場訓練](leaderboard/README.md#bnci-within)的第一名不同。再看 [WikiText-2 固定資料量](leaderboard/README.md#byte-end)和[近似等算力](scaling/tables.md)，哪種條件下加大模型才划算？

[跨模態原理與實驗](alignment/README.md)　·　[融合與錯配的配對差異](alignment/tables.md)　·　[Scaling Law 實驗](scaling/README.md)　·　[留出測試與等算力比較](scaling/tables.md)

### 時間序列基礎模型｜遮住一段線，模型在學什麼？

**[69 篇時間序列、EEG 與 ECG 圖鑑](timeseries/README.md)**　·　[比較綜述與論文數據](timeseries/review.md)　·　[2 分 32 秒華語動畫](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/Time-Series-FM-zh-TW.mp4)　·　[逐字稿與字幕](timeseries/video/README.md)　·　[論文與程式表](timeseries/index.csv)

從 [Chronos-3](timeseries/models/chronos3.md) 的預測區間，看到 [BrainOmni2](timeseries/models/brainomni2.md) 如何處理電極位置，再用 [HeartLang](timeseries/models/heartlang.md) 比較心搏間隔與波形。執行 `python timeseries/experiments.py` 可以驗證四個合成反例，包括受試者重疊如何讓分數虛高。分冊另列前導方法和專項對照，和多模態分冊分開計數。

**[EEG 研究專題　·　Chi-Sheng Chen 的 13 篇作品](timeseries/eeg.md)**　·　[LCM 預訓練架構圖](timeseries/diagrams/lcm-pretraining.svg)　·　[1 分 35 秒華語動畫](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/timeseries/video/EEG-LCM-zh-TW.mp4)　·　[字幕與逐字稿](timeseries/video/eeg.md)

### 多模態基礎模型｜鑰匙在哪個盒子裡？

**[49 篇多模態模型圖鑑](multimodal/README.md)**　·　[跨架構比較與論文實驗](multimodal/review.md)　·　[1 分 54 秒華語動畫](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/multimodal/video/Multimodal-FM-zh-TW.mp4)　·　[文獻與程式表](multimodal/index.csv)

從 [CLIP](multimodal/models/clip.md) 的整圖檢索，到 [ColPali](multimodal/models/colpali.md) 的局部比對，再看影音同步、圖像生成、機器人動作與 [EEG／MEG 跨感測器學習](multimodal/models/brainomni2.md)。執行 `python multimodal/demo.py colpali`，試著找出為什麼兩個詞各自匹配，答案仍然可能錯。分冊和主圖鑑有重疊，分開計數。

### 影音導讀｜大語言模型的演變

[![從 GPT-1 到 2026 年，22 層怎麼執行 44 次？華語旁白、繁體中文字幕，片長 3 分 50 秒](video/cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/video/LLM-Evolution-zh-TW.mp4)

**[觀看或下載影片](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/video/LLM-Evolution-zh-TW.mp4)**　·　[12 章筆記與官方資料](video/README.md)　·　[繁中字幕](video/LLM-Evolution-zh-TW.srt)

跟著「鑰匙放在哪裡？」看模型怎麼選線索、存鍵值和分配運算。00:37 有兩題看圖練習，02:54 回到 Nanbeige 的 22 層之謎。影片採用 AI 合成華語旁白與原創配樂。

[![Nanbeige architecture](diagrams/nanbeige-42.svg)](models/nanbeige-42.md)

### 查論文與原廠實作

每一列的「文獻」和「程式」可直接開啟原廠來源。[總表](docs/official.md) 另列權重與程式類型。進入模型頁可看到文獻全名和適用版本。表內「示範」連到本專案自行撰寫的 Python 實驗。SDK 指供應商的 API 用戶端，不包含底層模型。

### 三條讀法

| 想弄懂什麼 | 建議順序 | 跑完後看什麼 |
|---|---|---|
| 從零讀 Transformer | [GPT-1](models/gpt-1.md) → [GPT-2](models/gpt-2.md) → [LLaMA](models/llama.md) → [Llama 2](models/llama-2.md) | 正規化在加法前還是後、Q 與 KV 頭數是否相同 |
| 推論記憶體去了哪 | [Mistral](models/mistral.md) → [Mixtral](models/mixtral.md) → [DeepSeek-V3](models/deepseek-v3.md) → [V4.1](models/deepseek-v41.md) | 視窗、啟用專家、壓縮快取與跨層讀取各改了哪一項 |
| 深度與時間狀態 | [ALBERT](models/albert.md) → [Mamba](models/mamba.md) → [RWKV-7](models/rwkv-7.md) → [Nanbeige](models/nanbeige-42.md) → [Qwen4](models/qwen-4.md) | 迴圈是沿層、沿時間，還是對遮罩位置反覆預測 |

<table><tr><td width="50%"><a href="models/gpt-1.md"><img alt="GPT-1 Post-LN" src="diagrams/gpt-1.svg"/></a></td><td width="50%"><a href="models/qwen-4.md"><img alt="Qwen4 hybrid" src="diagrams/qwen-4.svg"/></a></td></tr><tr><td><a href="models/deepseek-v41.md"><img alt="DeepSeek causal encoder-decoder" src="diagrams/deepseek-v41.svg"/></a></td><td><a href="models/gpt-63-astra.md"><img alt="GPT-6.3 Astra interface only" src="diagrams/gpt-63-astra.svg"/></a></td></tr></table>

### 本機執行

需要 Python 3.10 以上。預設不下載模型、不讀 API 金鑰、不發出網路請求。只跑閉源介面練習可省略 PyTorch 安裝。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python demo.py --list
python demo.py nanbeige-42
python labs/loop_depth.py
python examples/gpt-1.py
python demo.py qwen-4 --length 24
python demo.py gpt-63-astra
python demo.py all > results.jsonl
python -m unittest discover -s tests -v
python tools/build.py --check
python tools/build.py --html dist/Atlas.html
```

Windows PowerShell 啟用虛擬環境可用 `.venv\Scripts\Activate.ps1`。以瀏覽器開啟最後一步產生的 HTML，可離線搜尋、放大圖、比較兩款模型及匯出 SVG。

不方便安裝時，可先讀 [152 份離線執行結果](data/demo-results.jsonl) 和 [22 層共享實驗輸出](data/loop-depth.json)。[重現說明](docs/method.md#results) 列出環境與判讀方式。

### 收錄原則

2026-12-27 快照共 **152 個代表版本**。以架構轉折和主要產品世代取樣，同架構的全部尺寸、量化衍生版及每日快照不逐一收錄。年份按相應版本首次公開論文、模型或發表年，年內依主題排列。每一列連到獨立圖、模型筆記和可直接執行的 Python 入口。

- **91 個結構案例**含 80 個以公開設定或模型卡為主要依據、9 個另參考社群轉換設定、2 個依論文或局部披露繪製。採小尺寸隨機權重檢查機制。完整深度實驗另列。
- **61 個 ◌ 介面案例**呈現公開行為或訓練流程。離線程式以合成正反例測試驗收規則，12 款另有選用的[真實 API 呼叫程式](docs/method.md#live)。沒有以猜測填入未公開尺寸。
- 表內 `Q / KV` 指代表注意力分支。MLA 僅列 Q，混合架構請看分層說明。`k / N + s` 表示路由選取數、候選池及共享專家。`—` 表示未列或不適用。深度中的乘號為重複趟數，加號分隔不同堆疊。

[2018](#2018)　[2019](#2019)　[2020](#2020)　[2021](#2021)　[2022](#2022)　[2023](#2023)　[2024](#2024)　[2025](#2025)　[2026](#2026)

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
