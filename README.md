# LLM Architecture Atlas

**從 GPT-1 到 2026 年的語言模型架構圖鑑**　·　繁體中文導讀　·　English diagrams　·　CPU Python

為什麼有些 3B 模型只存 22 層，卻會執行 44 次？為什麼比較大的模型反而需要較小的 KV 快取？這裡把每個模型的資料流、設計取捨、原始依據和能跑的實驗放在一起。

[閱讀比較與推導](docs/survey.md)　·　[規格與限制](docs/method.md)　·　[比較表 CSV](data/comparison.csv)　·　[結構化資料](data/models.json)

[![Nanbeige architecture](diagrams/nanbeige-42.svg)](models/nanbeige-42.md)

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

- **91 個結構案例**含 79 個以公開設定或模型卡為主要依據、9 個另參考社群轉換設定、3 個依論文或局部披露繪製。採小尺寸隨機權重檢查機制。完整深度實驗另列。
- **61 個 ◌ 介面案例**呈現公開行為或訓練流程。離線程式以合成正反例測試驗收規則，12 款另有選用的[真實 API 呼叫程式](docs/method.md#live)。沒有以猜測填入未公開尺寸。
- 表內 `Q / KV` 指代表注意力分支。MLA 僅列 Q，混合架構請看分層說明。`k / N + s` 表示路由選取數、候選池及共享專家。`—` 表示未列或不適用，`*` 只計已披露片段。深度中的乘號為重複趟數，加號為編碼器及解碼器。

[2018](#2018)　[2019](#2019)　[2020](#2020)　[2021](#2021)　[2022](#2022)　[2023](#2023)　[2024](#2024)　[2025](#2025)　[2026](#2026)

## 2018

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [GPT-1](models/gpt-1.md) | MHA | 12 | 12 / 12 | — | [圖](diagrams/gpt-1.svg) · [Py](examples/gpt-1.py) |
| [BERT Base · uncased](models/bert.md) | MHA | 12 | 12 / 12 | — | [圖](diagrams/bert.svg) · [Py](examples/bert.py) |

## 2019

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [GPT-2 · small](models/gpt-2.md) | MHA | 12 | 12 / 12 | — | [圖](diagrams/gpt-2.svg) · [Py](examples/gpt-2.py) |
| [Transformer-XL · WT103](models/transformer-xl.md) | Segment memory | 18 | 16 / 16 | — | [圖](diagrams/transformer-xl.svg) · [Py](examples/transformer-xl.py) |
| [RoBERTa Base](models/roberta.md) | MHA | 12 | 12 / 12 | — | [圖](diagrams/roberta.svg) · [Py](examples/roberta.py) |
| [ALBERT Base v2](models/albert.md) | MHA | 1 × 12 | 12 / 12 | — | [圖](diagrams/albert.svg) · [Py](examples/albert.py) |
| [DistilBERT · uncased](models/distilbert.md) | MHA | 6 | 12 / 12 | — | [圖](diagrams/distilbert.svg) · [Py](examples/distilbert.py) |
| [T5 Base](models/t5.md) | MHA | 12 + 12 | 12 / 12 | — | [圖](diagrams/t5.svg) · [Py](examples/t5.py) |
| [BART Large](models/bart.md) | MHA | 12 + 12 | 16 / 16 | — | [圖](diagrams/bart.svg) · [Py](examples/bart.py) |

## 2020

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [GPT-3 · 175B](models/gpt-3.md) | Alternating MHA | 96 | 96 / 96 | — | [圖](diagrams/gpt-3.svg) · [Py](examples/gpt-3.py) |

## 2021

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [Switch Base · 8 experts](models/switch.md) | MHA | 12 + 12 | 12 / 12 | 1 / 8 | [圖](diagrams/switch.svg) · [Py](examples/switch.py) |
| [GPT-J · 6B](models/gpt-j.md) | MHA | 28 | 16 / 16 | — | [圖](diagrams/gpt-j.svg) · [Py](examples/gpt-j.py) |

## 2022

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [GPT-NeoX · 20B](models/gpt-neox.md) | MHA | 44 | 64 / 64 | — | [圖](diagrams/gpt-neox.svg) · [Py](examples/gpt-neox.py) |
| [PaLM · 540B](models/palm.md) | MQA | 118 | 48 / 1 | — | [圖](diagrams/palm.svg) · [Py](examples/palm.py) |
| [OPT · 6.7B](models/opt.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/opt.svg) · [Py](examples/opt.py) |
| [BLOOM · 176B](models/bloom.md) | MHA | 70 | 112 / 112 | — | [圖](diagrams/bloom.svg) · [Py](examples/bloom.py) |
| [InstructGPT](models/instructgpt.md) | ◌ SFT / reward / PPO | — | — | — | [圖](diagrams/instructgpt.svg) · [Py](examples/instructgpt.py) |
| [GPT-3.5 · ChatGPT launch](models/gpt-35.md) | ◌ Dialogue with feedback | — | — | — | [圖](diagrams/gpt-35.svg) · [Py](examples/gpt-35.py) |

## 2023

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [Pythia · 6.9B](models/pythia.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/pythia.svg) · [Py](examples/pythia.py) |
| [LLaMA · 7B](models/llama.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/llama.svg) · [Py](examples/llama.py) |
| [RWKV-4 · 430M](models/rwkv-4.md) | TimeMix | 24 | — | — | [圖](diagrams/rwkv-4.svg) · [Py](examples/rwkv-4.py) |
| [Falcon · 7B](models/falcon.md) | MQA | 32 | 71 / 1 | — | [圖](diagrams/falcon.svg) · [Py](examples/falcon.py) |
| [Llama 2 · 70B](models/llama-2.md) | GQA | 80 | 64 / 8 | — | [圖](diagrams/llama-2.svg) · [Py](examples/llama-2.py) |
| [Qwen · 7B](models/qwen.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/qwen.svg) · [Py](examples/qwen.py) |
| [Mistral · 7B v0.1](models/mistral.md) | Sliding GQA | 32 | 32 / 8 | — | [圖](diagrams/mistral.svg) · [Py](examples/mistral.py) |
| [LLaVA 1.5 · 7B](models/llava-15.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/llava-15.svg) · [Py](examples/llava-15.py) |
| [Yi · 34B](models/yi.md) | GQA | 60 | 56 / 8 | — | [圖](diagrams/yi.svg) · [Py](examples/yi.py) |
| [DeepSeek LLM · 7B](models/deepseek-llm.md) | MHA | 30 | 32 / 32 | — | [圖](diagrams/deepseek-llm.svg) · [Py](examples/deepseek-llm.py) |
| [Mixtral · 8×7B](models/mixtral.md) | GQA | 32 | 32 / 8 | 2 / 8 | [圖](diagrams/mixtral.svg) · [Py](examples/mixtral.py) |
| [Mamba · 2.8B](models/mamba.md) | Selective SSM | 64 | — | — | [圖](diagrams/mamba.svg) · [Py](examples/mamba.py) |
| [GPT-4](models/gpt-4.md) | ◌ Multimodal Transformer | — | — | — | [圖](diagrams/gpt-4.svg) · [Py](examples/gpt-4.py) |
| [GPT-4 Turbo](models/gpt-4-turbo.md) | ◌ Long-context API | — | — | — | [圖](diagrams/gpt-4-turbo.svg) · [Py](examples/gpt-4-turbo.py) |
| [Claude 1](models/claude.md) | ◌ Conversational assistant | — | — | — | [圖](diagrams/claude.svg) · [Py](examples/claude.py) |
| [Claude 2](models/claude-2.md) | ◌ Document analysis | — | — | — | [圖](diagrams/claude-2.svg) · [Py](examples/claude-2.py) |
| [Gemini 1.0 Pro](models/gemini-1.md) | ◌ Native multimodal family | — | — | — | [圖](diagrams/gemini-1.svg) · [Py](examples/gemini-1.py) |

## 2024

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [DeepSeekMoE · 16B](models/deepseek-moe.md) | MHA | 28 | 16 / 16 | 6 / 64 + 2 | [圖](diagrams/deepseek-moe.svg) · [Py](examples/deepseek-moe.py) |
| [Qwen1.5 · 7B](models/qwen-15.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/qwen-15.svg) · [Py](examples/qwen-15.py) |
| [Gemma · 7B](models/gemma.md) | MHA | 28 | 16 / 16 | — | [圖](diagrams/gemma.svg) · [Py](examples/gemma.py) |
| [Grok-1 · 314B](models/grok-1.md) | GQA | 64 | 48 / 8 | 2 / 8 | [圖](diagrams/grok-1.svg) · [Py](examples/grok-1.py) |
| [Jamba · v0.1](models/jamba.md) | Mamba / GQA | 32 | 32 / 8 | 2 / 16 | [圖](diagrams/jamba.svg) · [Py](examples/jamba.py) |
| [Llama 3 · 8B](models/llama-3.md) | GQA | 32 | 32 / 8 | — | [圖](diagrams/llama-3.svg) · [Py](examples/llama-3.py) |
| [Phi-3 Mini · 4K](models/phi-3.md) | MHA | 32 | 32 / 32 | — | [圖](diagrams/phi-3.svg) · [Py](examples/phi-3.py) |
| [DeepSeek-V2](models/deepseek-v2.md) | MLA | 60 | 128 Q | 6 / 160 + 2 | [圖](diagrams/deepseek-v2.svg) · [Py](examples/deepseek-v2.py) |
| [Mamba-2 · 2.7B](models/mamba-2.md) | SSD mixer | 64 | — | — | [圖](diagrams/mamba-2.svg) · [Py](examples/mamba-2.py) |
| [Qwen2 · 7B](models/qwen-2.md) | GQA | 28 | 28 / 4 | — | [圖](diagrams/qwen-2.svg) · [Py](examples/qwen-2.py) |
| [Gemma 2 · 9B](models/gemma-2.md) | Alternating GQA | 42 | 16 / 8 | — | [圖](diagrams/gemma-2.svg) · [Py](examples/gemma-2.py) |
| [Llama 3.1 · 8B](models/llama-31.md) | GQA | 32 | 32 / 8 | — | [圖](diagrams/llama-31.svg) · [Py](examples/llama-31.py) |
| [Qwen2.5 · 7B](models/qwen-25.md) | GQA | 28 | 28 / 4 | — | [圖](diagrams/qwen-25.svg) · [Py](examples/qwen-25.py) |
| [OLMo 2 · 7B](models/olmo-2.md) | QK-norm MHA | 32 | 32 / 32 | — | [圖](diagrams/olmo-2.svg) · [Py](examples/olmo-2.py) |
| [Llama 3.3 · 70B Instruct](models/llama-33.md) | GQA | 80 | 64 / 8 | — | [圖](diagrams/llama-33.svg) · [Py](examples/llama-33.py) |
| [Phi-4 · 14B](models/phi-4.md) | GQA | 40 | 40 / 10 | — | [圖](diagrams/phi-4.svg) · [Py](examples/phi-4.py) |
| [DeepSeek-V3](models/deepseek-v3.md) | MLA | 61 | 128 Q | 8 / 256 + 1 | [圖](diagrams/deepseek-v3.svg) · [Py](examples/deepseek-v3.py) |
| [GPT-4o](models/gpt-4o.md) | ◌ Native multimodal model | — | — | — | [圖](diagrams/gpt-4o.svg) · [Py](examples/gpt-4o.py) |
| [OpenAI o1](models/o1.md) | ◌ Inference-time reasoning | — | — | — | [圖](diagrams/o1.svg) · [Py](examples/o1.py) |
| [Claude 3 Opus](models/claude-3.md) | ◌ Visual document reading | — | — | — | [圖](diagrams/claude-3.svg) · [Py](examples/claude-3.py) |
| [Claude 3.5 Sonnet](models/claude-35.md) | ◌ Code and visual iteration | — | — | — | [圖](diagrams/claude-35.svg) · [Py](examples/claude-35.py) |
| [Gemini 1.5 Pro](models/gemini-15.md) | ◌ MoE · public description | — | — | — | [圖](diagrams/gemini-15.svg) · [Py](examples/gemini-15.py) |
| [Grok-2 Beta](models/grok-2.md) | ◌ Assistant response | — | — | — | [圖](diagrams/grok-2.svg) · [Py](examples/grok-2.py) |
| [Gemini 2.0 Flash](models/gemini-2.md) | ◌ Native tool use | — | — | — | [圖](diagrams/gemini-2.svg) · [Py](examples/gemini-2.py) |

## 2025

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [DeepSeek-R1](models/deepseek-r1.md) | MLA | 61 | 128 Q | 8 / 256 + 1 | [圖](diagrams/deepseek-r1.svg) · [Py](examples/deepseek-r1.py) |
| [LLaDA · 8B Base](models/llada.md) | Bidirectional MHA | 32 | 32 / 32 | — | [圖](diagrams/llada.svg) · [Py](examples/llada.py) |
| [RWKV-7 · Goose 0.1B](models/rwkv-7.md) | Matrix state | 12 | — | — | [圖](diagrams/rwkv-7.svg) · [Py](examples/rwkv-7.py) |
| [Gemma 3 · 4B IT](models/gemma-3.md) | Local / global GQA | 34 | 8 / 4 | — | [圖](diagrams/gemma-3.svg) · [Py](examples/gemma-3.py) |
| [Llama 4 Scout · 17B-16E](models/llama-4.md) | Chunk / global GQA | 48 | 40 / 8 | 1 / 16 + 1 | [圖](diagrams/llama-4.svg) · [Py](examples/llama-4.py) |
| [Qwen3 · 8B](models/qwen-3.md) | QK-norm GQA | 36 | 32 / 8 | — | [圖](diagrams/qwen-3.svg) · [Py](examples/qwen-3.py) |
| [Qwen3 · 235B-A22B](models/qwen-3-moe.md) | QK-norm GQA | 94 | 64 / 4 | 8 / 128 | [圖](diagrams/qwen-3-moe.svg) · [Py](examples/qwen-3-moe.py) |
| [ERNIE 4.5 · 21B-A3B](models/ernie-45.md) | GQA | 28 | 20 / 4 | 6 / 64 + 2 | [圖](diagrams/ernie-45.svg) · [Py](examples/ernie-45.py) |
| [Kimi K2 · Base](models/kimi-k2.md) | MLA | 61 | 64 Q | 8 / 384 + 1 | [圖](diagrams/kimi-k2.svg) · [Py](examples/kimi-k2.py) |
| [SmolLM3 · 3B](models/smollm-3.md) | GQA | 36 | 16 / 4 | — | [圖](diagrams/smollm-3.svg) · [Py](examples/smollm-3.py) |
| [LFM2 · 1.2B](models/lfm-2.md) | ShortConv / GQA | 16 | 32 / 8 | — | [圖](diagrams/lfm-2.svg) · [Py](examples/lfm-2.py) |
| [GLM-4.5](models/glm-45.md) | GQA | 92 | 96 / 8 | 8 / 160 + 1 | [圖](diagrams/glm-45.svg) · [Py](examples/glm-45.py) |
| [gpt-oss · 20B](models/gpt-oss-20b.md) | Local / global GQA | 24 | 64 / 8 | 4 / 32 | [圖](diagrams/gpt-oss-20b.svg) · [Py](examples/gpt-oss-20b.py) |
| [gpt-oss · 120B](models/gpt-oss-120b.md) | Local / global GQA | 36 | 64 / 8 | 4 / 128 | [圖](diagrams/gpt-oss-120b.svg) · [Py](examples/gpt-oss-120b.py) |
| [DeepSeek-V3.1](models/deepseek-v31.md) | MLA | 61 | 128 Q | 8 / 256 + 1 | [圖](diagrams/deepseek-v31.svg) · [Py](examples/deepseek-v31.py) |
| [Seed-OSS · 36B Base](models/seed-oss.md) | GQA | 64 | 80 / 8 | — | [圖](diagrams/seed-oss.svg) · [Py](examples/seed-oss.py) |
| [Qwen3-Next · 80B-A3B](models/qwen-3-next.md) | Gated DeltaNet / GQA | 48 | 16 / 2 | 10 / 512 + 1 | [圖](diagrams/qwen-3-next.svg) · [Py](examples/qwen-3-next.py) |
| [Qwen3-VL · 8B Instruct](models/qwen-3-vl.md) | QK-norm GQA | 36 | 32 / 8 | — | [圖](diagrams/qwen-3-vl.svg) · [Py](examples/qwen-3-vl.py) |
| [MiniMax M2](models/minimax-m2.md) | GQA | 62 | 48 / 8 | 8 / 256 | [圖](diagrams/minimax-m2.svg) · [Py](examples/minimax-m2.py) |
| [Kimi Linear · 48B-A3B](models/kimi-linear.md) | KDA / MLA | 27 | 32 Q | 8 / 256 + 1 | [圖](diagrams/kimi-linear.svg) · [Py](examples/kimi-linear.py) |
| [DeepSeek-V3.2](models/deepseek-v32.md) | DSA + MLA | 61 | 128 Q | 8 / 256 + 1 | [圖](diagrams/deepseek-v32.svg) · [Py](examples/deepseek-v32.py) |
| [Mistral Large 3 · 675B](models/mistral-large-3.md) | MLA | 61 | 128 Q | 4 / 128 + 1 | [圖](diagrams/mistral-large-3.svg) · [Py](examples/mistral-large-3.py) |
| [Nemotron 3 Nano · 30B-A3B](models/nemotron-3-nano.md) | Mamba-2 / GQA | 52 | 32 / 2 | 6 / 128 + 1 | [圖](diagrams/nemotron-3-nano.svg) · [Py](examples/nemotron-3-nano.py) |
| [OpenAI o3-mini](models/o3-mini.md) | ◌ Selectable effort | — | — | — | [圖](diagrams/o3-mini.svg) · [Py](examples/o3-mini.py) |
| [GPT-4.5](models/gpt-45.md) | ◌ Broad pretraining | — | — | — | [圖](diagrams/gpt-45.svg) · [Py](examples/gpt-45.py) |
| [GPT-4.1](models/gpt-41.md) | ◌ Long-context coding | — | — | — | [圖](diagrams/gpt-41.svg) · [Py](examples/gpt-41.py) |
| [OpenAI o3](models/o3.md) | ◌ Reasoning with tools | — | — | — | [圖](diagrams/o3.svg) · [Py](examples/o3.py) |
| [OpenAI o4-mini](models/o4-mini.md) | ◌ Compact visual reasoning | — | — | — | [圖](diagrams/o4-mini.svg) · [Py](examples/o4-mini.py) |
| [GPT-5 · ChatGPT system](models/gpt-5.md) | ◌ Fast / thinking router | — | — | — | [圖](diagrams/gpt-5.svg) · [Py](examples/gpt-5.py) |
| [GPT-5.1](models/gpt-51.md) | ◌ Instant and Thinking | — | — | — | [圖](diagrams/gpt-51.svg) · [Py](examples/gpt-51.py) |
| [GPT-5.2](models/gpt-52.md) | ◌ Professional artifacts | — | — | — | [圖](diagrams/gpt-52.svg) · [Py](examples/gpt-52.py) |
| [Claude 3.7 Sonnet](models/claude-37.md) | ◌ Extended thinking | — | — | — | [圖](diagrams/claude-37.svg) · [Py](examples/claude-37.py) |
| [Grok 3 Beta](models/grok-3.md) | ◌ Reasoning modes | — | — | — | [圖](diagrams/grok-3.svg) · [Py](examples/grok-3.py) |
| [Gemini 2.5 Pro](models/gemini-25.md) | ◌ Thinking model | — | — | — | [圖](diagrams/gemini-25.svg) · [Py](examples/gemini-25.py) |
| [Claude Opus 4](models/claude-4.md) | ◌ Interleaved tool calls | — | — | — | [圖](diagrams/claude-4.svg) · [Py](examples/claude-4.py) |
| [Grok 4](models/grok-4.md) | ◌ Search and computation | — | — | — | [圖](diagrams/grok-4.svg) · [Py](examples/grok-4.py) |
| [Claude Sonnet 4.5](models/claude-45.md) | ◌ Long coding sessions | — | — | — | [圖](diagrams/claude-45.svg) · [Py](examples/claude-45.py) |
| [Gemini 3 Pro](models/gemini-3.md) | ◌ Cross-modal reasoning | — | — | — | [圖](diagrams/gemini-3.svg) · [Py](examples/gemini-3.py) |

## 2026

| 模型與評析 | 重點 | 深度 | Q / KV | 專家 k / N + 共用 | 檔案 |
|---|---|---:|---:|---:|---|
| [Kimi K2.5](models/kimi-k25.md) | MLA | 61 | 64 Q | 8 / 384 + 1 | [圖](diagrams/kimi-k25.svg) · [Py](examples/kimi-k25.py) |
| [Nanbeige 4.1 · 3B](models/nanbeige-41.md) | GQA | 32 | 20 / 4 | — | [圖](diagrams/nanbeige-41.svg) · [Py](examples/nanbeige-41.py) |
| [Qwen3.5 · 35B-A3B](models/qwen-35.md) | Gated DeltaNet / GQA | 40 | 16 / 2 | 8 / 256 + 1 | [圖](diagrams/qwen-35.svg) · [Py](examples/qwen-35.py) |
| [Gemma 4 · 31B IT](models/gemma-4.md) | Local / global GQA | 60 | 32 / 16 | — | [圖](diagrams/gemma-4.svg) · [Py](examples/gemma-4.py) |
| [Gemma 4 · 26B-A4B](models/gemma-4-moe.md) | Local / global GQA | 30 | 16 / 8 | 8 / 128 | [圖](diagrams/gemma-4-moe.svg) · [Py](examples/gemma-4-moe.py) |
| [Qwen3.6 · 35B-A3B](models/qwen-36.md) | Gated DeltaNet / GQA | 40 | 16 / 2 | 8 / 256 + 1 | [圖](diagrams/qwen-36.svg) · [Py](examples/qwen-36.py) |
| [DeepSeek-V4 Pro](models/deepseek-v4.md) | CSA / HCA | 61 | 128 Q | 6 / 384 + 1 | [圖](diagrams/deepseek-v4.svg) · [Py](examples/deepseek-v4.py) |
| [MiniMax M3](models/minimax-m3.md) | Block-sparse GQA | 60 | 64 / 4 | 4 / 128 + 1 | [圖](diagrams/minimax-m3.svg) · [Py](examples/minimax-m3.py) |
| [Nanbeige 4.2 · 3B](models/nanbeige-42.md) | GQA | 22 × 2 | 48 / 8 | — | [圖](diagrams/nanbeige-42.svg) · [Py](examples/nanbeige-42.py) |
| [Mistral Large 4 · 1T-A52B](models/mistral-large-4.md) | DSA + MLA | 72 | 64 Q | 4 / 128 + 1 | [圖](diagrams/mistral-large-4.svg) · [Py](examples/mistral-large-4.py) |
| [GLM-5.3](models/glm-53.md) | DSA + MLA | 78 | 64 Q | 8 / 256 + 1 | [圖](diagrams/glm-53.svg) · [Py](examples/glm-53.py) |
| [Qwen3.8 Flash Next](models/qwen-38.md) | DeltaNet / QSA | 48 | 24 / 2 | 10 / 512 + 1 | [圖](diagrams/qwen-38.svg) · [Py](examples/qwen-38.py) |
| [Kimi K3](models/kimi-k3.md) | KDA / gated MLA | 93 | 96 Q | 16 / 896 + 2 | [圖](diagrams/kimi-k3.svg) · [Py](examples/kimi-k3.py) |
| [Muse Spark Open · 816B](models/muse-spark-open.md) | Gated GQA | 62 | 128 / 16 | 8 / 256 | [圖](diagrams/muse-spark-open.svg) · [Py](examples/muse-spark-open.py) |
| [GLM-5.4](models/glm-54.md) | Sparse attention | 28 × 2* | — | — | [圖](diagrams/glm-54.svg) · [Py](examples/glm-54.py) |
| [Kimi K3.1 Pro](models/kimi-k31.md) | KDA / gated DSA | 93 | 96 Q | 16 / 896 + 2 | [圖](diagrams/kimi-k31.svg) · [Py](examples/kimi-k31.py) |
| [Qwen4 · 35B-A3B](models/qwen-4.md) | DeltaNet / QSA | 40 | 16 / 2 | 8 / 256 + 1 | [圖](diagrams/qwen-4.svg) · [Py](examples/qwen-4.py) |
| [DeepSeek-V4.1 Flash 1214](models/deepseek-v41.md) | CSA2 + shared KV | 40 | 64 Q | 6 / 384 + 1 | [圖](diagrams/deepseek-v41.svg) · [Py](examples/deepseek-v41.py) |
| [MiniMax M3.1 Flash](models/minimax-m31.md) | Block-sparse GQA | 60 | 64 / 4 | 4 / 128 + 1 | [圖](diagrams/minimax-m31.svg) · [Py](examples/minimax-m31.py) |
| [Mistral 5 Nano Preview](models/mistral-5-nano.md) | DSA + MQA | 72 | 16 / 1 | 10 / 512 + 1 | [圖](diagrams/mistral-5-nano.svg) · [Py](examples/mistral-5-nano.py) |
| [Mistral 5 Flash Preview](models/mistral-5-flash.md) | DSA + MQA | 92 | 32 / 1 | 10 / 512 + 1 | [圖](diagrams/mistral-5-flash.svg) · [Py](examples/mistral-5-flash.py) |
| [GLM-5](models/glm-5.md) | DSA + MLA | 78 | 64 Q | 8 / 256 + 1 | [圖](diagrams/glm-5.svg) · [Py](examples/glm-5.py) |
| [DeepSeek-V4 Flash](models/deepseek-v4-flash.md) | CSA / HCA | 43 | 64 Q | 6 / 256 + 1 | [圖](diagrams/deepseek-v4-flash.svg) · [Py](examples/deepseek-v4-flash.py) |
| [GPT-5.3 Codex](models/gpt-53-codex.md) | ◌ Agentic software work | — | — | — | [圖](diagrams/gpt-53-codex.svg) · [Py](examples/gpt-53-codex.py) |
| [GPT-5.3 Instant](models/gpt-53.md) | ◌ Conversational answers | — | — | — | [圖](diagrams/gpt-53.svg) · [Py](examples/gpt-53.py) |
| [GPT-5.4](models/gpt-54.md) | ◌ Computer use | — | — | — | [圖](diagrams/gpt-54.svg) · [Py](examples/gpt-54.py) |
| [GPT-5.5](models/gpt-55.md) | ◌ Multi-step delegation | — | — | — | [圖](diagrams/gpt-55.svg) · [Py](examples/gpt-55.py) |
| [GPT-5.6 Sol](models/gpt-56.md) | ◌ Sol flagship tier | — | — | — | [圖](diagrams/gpt-56.svg) · [Py](examples/gpt-56.py) |
| [GPT-6 Astra](models/gpt-6.md) | ◌ Cross-window work | — | — | — | [圖](diagrams/gpt-6.svg) · [Py](examples/gpt-6.py) |
| [GPT-6 Sol](models/gpt-6-sol.md) | ◌ Balanced agent workflows | — | — | — | [圖](diagrams/gpt-6-sol.svg) · [Py](examples/gpt-6-sol.py) |
| [GPT-6 Luna](models/gpt-6-luna.md) | ◌ High-volume work | — | — | — | [圖](diagrams/gpt-6-luna.svg) · [Py](examples/gpt-6-luna.py) |
| [GPT-6.1 Sol](models/gpt-61-sol.md) | ◌ Cached context | — | — | — | [圖](diagrams/gpt-61-sol.svg) · [Py](examples/gpt-61-sol.py) |
| [GPT-6.1 Terra](models/gpt-61-terra.md) | ◌ Visual interaction | — | — | — | [圖](diagrams/gpt-61-terra.svg) · [Py](examples/gpt-61-terra.py) |
| [GPT-6.2 Astra](models/gpt-62.md) | ◌ Document and code edits | — | — | — | [圖](diagrams/gpt-62.svg) · [Py](examples/gpt-62.py) |
| [GPT-6.2 Sol](models/gpt-62-sol.md) | ◌ Coordinated tool use | — | — | — | [圖](diagrams/gpt-62-sol.svg) · [Py](examples/gpt-62-sol.py) |
| [GPT-6.3 Astra](models/gpt-63-astra.md) | ◌ Persistent reasoning option | — | — | — | [圖](diagrams/gpt-63-astra.svg) · [Py](examples/gpt-63-astra.py) |
| [Claude Opus 4.6](models/claude-46.md) | ◌ Long-context agent | — | — | — | [圖](diagrams/claude-46.svg) · [Py](examples/claude-46.py) |
| [Gemini 3.1 Pro](models/gemini-31.md) | ◌ Complex reasoning | — | — | — | [圖](diagrams/gemini-31.svg) · [Py](examples/gemini-31.py) |
| [Claude Opus 4.7](models/claude-47.md) | ◌ High-resolution vision | — | — | — | [圖](diagrams/claude-47.svg) · [Py](examples/claude-47.py) |
| [Claude Opus 4.8](models/claude-48.md) | ◌ Agentic engineering | — | — | — | [圖](diagrams/claude-48.svg) · [Py](examples/claude-48.py) |
| [Gemini 3.5 Flash](models/gemini-35.md) | ◌ Action-oriented workflows | — | — | — | [圖](diagrams/gemini-35.svg) · [Py](examples/gemini-35.py) |
| [Claude Fable 5](models/claude-fable-5.md) | ◌ Extended agent work | — | — | — | [圖](diagrams/claude-fable-5.svg) · [Py](examples/claude-fable-5.py) |
| [Claude Opus 5](models/claude-5.md) | ◌ Long-running tasks | — | — | — | [圖](diagrams/claude-5.svg) · [Py](examples/claude-5.py) |
| [Gemini 3.8 Flash](models/gemini-38.md) | ◌ High-throughput coding | — | — | — | [圖](diagrams/gemini-38.svg) · [Py](examples/gemini-38.py) |
| [Claude Opus 5.5](models/claude-55.md) | ◌ Research and coding | — | — | — | [圖](diagrams/claude-55.svg) · [Py](examples/claude-55.py) |
| [Gemini 4 Argon](models/gemini-4-argon.md) | ◌ Historical model ID | — | — | — | [圖](diagrams/gemini-4-argon.svg) · [Py](examples/gemini-4-argon.py) |
| [Claude Fable 5.2](models/claude-fable-52.md) | ◌ High-effort reasoning | — | — | — | [圖](diagrams/claude-fable-52.svg) · [Py](examples/claude-fable-52.py) |
| [Gemini 4 Carbon](models/gemini-4-carbon.md) | ◌ Multimodal reasoning | — | — | — | [圖](diagrams/gemini-4-carbon.svg) · [Py](examples/gemini-4-carbon.py) |
| [Gemini 4 Neon](models/gemini-4-neon.md) | ◌ Fast task completion | — | — | — | [圖](diagrams/gemini-4-neon.svg) · [Py](examples/gemini-4-neon.py) |
| [Gemini 4 Live](models/gemini-4-live.md) | ◌ Real-time interaction | — | — | — | [圖](diagrams/gemini-4-live.svg) · [Py](examples/gemini-4-live.py) |
| [Grok 4.7](models/grok-47.md) | ◌ Agent tools | — | — | — | [圖](diagrams/grok-47.svg) · [Py](examples/grok-47.py) |
| [Claude Opus 5.6](models/claude-opus-56.md) | ◌ Spatial reasoning | — | — | — | [圖](diagrams/claude-opus-56.svg) · [Py](examples/claude-opus-56.py) |
| [Claude Sonnet 5.6](models/claude-sonnet-56.md) | ◌ High-volume analysis | — | — | — | [圖](diagrams/claude-sonnet-56.svg) · [Py](examples/claude-sonnet-56.py) |
| [Gemini Helium](models/gemini-helium.md) | ◌ High-volume inference | — | — | — | [圖](diagrams/gemini-helium.svg) · [Py](examples/gemini-helium.py) |
| [Claude Haiku 5.5](models/claude-haiku-55.md) | ◌ Classification and routing | — | — | — | [圖](diagrams/claude-haiku-55.svg) · [Py](examples/claude-haiku-55.py) |
