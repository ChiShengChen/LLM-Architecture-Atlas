# 官方論文與程式總表

[回圖鑑](../README.md) · [比較表 CSV](../data/comparison.csv) · [資料定義](method.md)

點模型名稱可看單篇筆記、原始文獻全名和相關家族報告。點文獻、程式或權重欄可直達外部來源。
模型實作可以閱讀網路本體，部分實作只含特定模組。官方專案可能只提供部署方式。Python SDK 只含服務用戶端，歷史版本可能已停用。權重欄的「—」表示沒有在本表列出對應檢查點。

[2018](#2018)　·　[2019](#2019)　·　[2020](#2020)　·　[2021](#2021)　·　[2022](#2022)　·　[2023](#2023)　·　[2024](#2024)　·　[2025](#2025)　·　[2026](#2026)

## 2018

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [GPT-1](../models/gpt-1.md) | [論文／技術報告](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) | [模型實作](https://github.com/openai/finetune-transformer-lm/blob/master/train.py) | [轉換／託管權重](https://huggingface.co/openai-community/openai-gpt) | [Python](../examples/gpt-1.py) |
| [BERT Base · uncased](../models/bert.md) | [論文／技術報告 · 1810.04805](https://arxiv.org/abs/1810.04805) | [模型實作](https://github.com/google-research/bert/blob/master/modeling.py) | [轉換／託管權重](https://huggingface.co/google-bert/bert-base-uncased) | [Python](../examples/bert.py) |

## 2019

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [GPT-2 · small](../models/gpt-2.md) | [論文／技術報告](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) | [模型實作](https://github.com/openai/gpt-2/blob/master/src/model.py) | [轉換／託管權重](https://huggingface.co/openai-community/gpt2) | [Python](../examples/gpt-2.py) |
| [Transformer-XL · WT103](../models/transformer-xl.md) | [論文／技術報告 · 1901.02860](https://arxiv.org/abs/1901.02860) | [模型實作](https://github.com/kimiyoung/transformer-xl) | [轉換／託管權重](https://huggingface.co/transfo-xl/transfo-xl-wt103) | [Python](../examples/transformer-xl.py) |
| [RoBERTa Base](../models/roberta.md) | [論文／技術報告 · 1907.11692](https://arxiv.org/abs/1907.11692) | [官方專案](https://github.com/facebookresearch/fairseq/blob/main/examples/roberta/README.md) | [原廠模型](https://huggingface.co/FacebookAI/roberta-base) | [Python](../examples/roberta.py) |
| [ALBERT Base v2](../models/albert.md) | [論文／技術報告 · 1909.11942](https://arxiv.org/abs/1909.11942) | [模型實作](https://github.com/google-research/albert/blob/master/modeling.py) | [轉換／託管權重](https://huggingface.co/albert/albert-base-v2) | [Python](../examples/albert.py) |
| [DistilBERT · uncased](../models/distilbert.md) | [論文／技術報告 · 1910.01108](https://arxiv.org/abs/1910.01108) | [模型實作](https://github.com/huggingface/transformers/blob/main/src/transformers/models/distilbert/modeling_distilbert.py) | [原廠模型](https://huggingface.co/distilbert/distilbert-base-uncased) | [Python](../examples/distilbert.py) |
| [T5 Base](../models/t5.md) | [論文／技術報告 · 1910.10683](https://arxiv.org/abs/1910.10683) | [訓練框架](https://github.com/google-research/text-to-text-transfer-transformer) | [轉換／託管權重](https://huggingface.co/google-t5/t5-base) | [Python](../examples/t5.py) |
| [BART Large](../models/bart.md) | [論文／技術報告 · 1910.13461](https://arxiv.org/abs/1910.13461) | [官方專案](https://github.com/facebookresearch/fairseq/blob/main/examples/bart/README.md) | [原廠模型](https://huggingface.co/facebook/bart-large) | [Python](../examples/bart.py) |

## 2020

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [GPT-3 · 175B](../models/gpt-3.md) | [論文／技術報告 · 2005.14165](https://arxiv.org/abs/2005.14165) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-3.py) |

## 2021

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [Switch Base · 8 experts](../models/switch.md) | [論文／技術報告 · 2101.03961](https://arxiv.org/abs/2101.03961) | [部分實作](https://github.com/tensorflow/mesh/blob/master/mesh_tensorflow/transformer/moe.py) | [原廠模型](https://huggingface.co/google/switch-base-8) | [Python](../examples/switch.py) |
| [GPT-J · 6B](../models/gpt-j.md) | [模型卡](https://huggingface.co/EleutherAI/gpt-j-6b) | [模型實作](https://github.com/kingoflolz/mesh-transformer-jax) | [原廠模型](https://huggingface.co/EleutherAI/gpt-j-6b) | [Python](../examples/gpt-j.py) |

## 2022

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [GPT-NeoX · 20B](../models/gpt-neox.md) | [論文／技術報告 · 2204.06745](https://arxiv.org/abs/2204.06745) | [訓練框架](https://github.com/EleutherAI/gpt-neox) | [原廠模型](https://huggingface.co/EleutherAI/gpt-neox-20b) | [Python](../examples/gpt-neox.py) |
| [PaLM · 540B](../models/palm.md) | [論文／技術報告 · 2204.02311](https://arxiv.org/abs/2204.02311) | [Python SDK](https://github.com/google-gemini/deprecated-generative-ai-python) | — | [Python](../examples/palm.py) |
| [OPT · 6.7B](../models/opt.md) | [論文／技術報告 · 2205.01068](https://arxiv.org/abs/2205.01068) | [訓練框架](https://github.com/facebookresearch/metaseq) | [原廠模型](https://huggingface.co/facebook/opt-6.7b) | [Python](../examples/opt.py) |
| [BLOOM · 176B](../models/bloom.md) | [論文／技術報告 · 2211.05100](https://arxiv.org/abs/2211.05100) | [訓練框架](https://github.com/bigscience-workshop/Megatron-DeepSpeed) | [原廠模型](https://huggingface.co/bigscience/bloom) | [Python](../examples/bloom.py) |
| [InstructGPT](../models/instructgpt.md) | [論文／技術報告 · 2203.02155](https://arxiv.org/abs/2203.02155) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/instructgpt.py) |
| [GPT-3.5 · ChatGPT launch](../models/gpt-35.md) | [版本公告](https://openai.com/index/chatgpt/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-35.py) |

## 2023

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [Pythia · 6.9B](../models/pythia.md) | [論文／技術報告 · 2304.01373](https://arxiv.org/abs/2304.01373) | [官方專案](https://github.com/EleutherAI/pythia) | [原廠模型](https://huggingface.co/EleutherAI/pythia-6.9b) | [Python](../examples/pythia.py) |
| [LLaMA · 7B](../models/llama.md) | [論文／技術報告 · 2302.13971](https://arxiv.org/abs/2302.13971) | [模型實作](https://github.com/meta-llama/llama/blob/llama_v1/llama/model.py) | — | [Python](../examples/llama.py) |
| [RWKV-4 · 430M](../models/rwkv-4.md) | [論文／技術報告 · 2305.13048](https://arxiv.org/abs/2305.13048) | [模型實作](https://github.com/BlinkDL/RWKV-LM/blob/main/RWKV-v4/src/model.py) | [轉換／託管權重](https://huggingface.co/RWKV/rwkv-4-430m-pile) | [Python](../examples/rwkv-4.py) |
| [Falcon · 7B](../models/falcon.md) | [論文／技術報告 · 2311.16867](https://arxiv.org/abs/2311.16867) | [模型實作](https://huggingface.co/tiiuae/falcon-7b/blob/main/modeling_falcon.py) | [原廠模型](https://huggingface.co/tiiuae/falcon-7b) | [Python](../examples/falcon.py) |
| [Llama 2 · 70B](../models/llama-2.md) | [論文／技術報告 · 2307.09288](https://arxiv.org/abs/2307.09288) | [模型實作](https://github.com/meta-llama/llama/blob/main/llama/model.py) | [原廠模型](https://huggingface.co/meta-llama/Llama-2-70b-hf) | [Python](../examples/llama-2.py) |
| [Qwen · 7B](../models/qwen.md) | [論文／技術報告 · 2309.16609](https://arxiv.org/abs/2309.16609) | [模型實作](https://huggingface.co/Qwen/Qwen-7B/blob/main/modeling_qwen.py) | [原廠模型](https://huggingface.co/Qwen/Qwen-7B) | [Python](../examples/qwen.py) |
| [Mistral · 7B v0.1](../models/mistral.md) | [論文／技術報告 · 2310.06825](https://arxiv.org/abs/2310.06825) | [模型實作](https://github.com/mistralai/mistral-inference) | [原廠模型](https://huggingface.co/mistralai/Mistral-7B-v0.1) | [Python](../examples/mistral.py) |
| [LLaVA 1.5 · 7B](../models/llava-15.md) | [論文／技術報告 · 2310.03744](https://arxiv.org/abs/2310.03744) | [官方專案](https://github.com/haotian-liu/LLaVA) | [原廠模型](https://huggingface.co/liuhaotian/llava-v1.5-7b) | [Python](../examples/llava-15.py) |
| [Yi · 34B](../models/yi.md) | [論文／技術報告 · 2403.04652](https://arxiv.org/abs/2403.04652) | [官方專案](https://github.com/01-ai/Yi) | [原廠模型](https://huggingface.co/01-ai/Yi-34B) | [Python](../examples/yi.py) |
| [DeepSeek LLM · 7B](../models/deepseek-llm.md) | [論文／技術報告 · 2401.02954](https://arxiv.org/abs/2401.02954) | [官方專案](https://github.com/deepseek-ai/DeepSeek-LLM) | [原廠模型](https://huggingface.co/deepseek-ai/deepseek-llm-7b-base) | [Python](../examples/deepseek-llm.py) |
| [Mixtral · 8×7B](../models/mixtral.md) | [論文／技術報告 · 2401.04088](https://arxiv.org/abs/2401.04088) | [模型實作](https://github.com/mistralai/mistral-inference) | [原廠模型](https://huggingface.co/mistralai/Mixtral-8x7B-v0.1) | [Python](../examples/mixtral.py) |
| [Mamba · 2.8B](../models/mamba.md) | [論文／技術報告 · 2312.00752](https://arxiv.org/abs/2312.00752) | [模型實作](https://github.com/state-spaces/mamba/blob/main/mamba_ssm/modules/mamba_simple.py) | [原廠模型](https://huggingface.co/state-spaces/mamba-2.8b) | [Python](../examples/mamba.py) |
| [GPT-4](../models/gpt-4.md) | [論文／技術報告 · 2303.08774](https://arxiv.org/abs/2303.08774) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-4.py) |
| [GPT-4 Turbo](../models/gpt-4-turbo.md) | [版本公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-4-turbo.py) |
| [Claude 1](../models/claude.md) | [版本公告](https://www.anthropic.com/news/introducing-claude) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude.py) |
| [Claude 2](../models/claude-2.md) | [模型卡](https://www-cdn.anthropic.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226/Model-Card-Claude2.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-2.py) |
| [Gemini 1.0 Pro](../models/gemini-1.md) | [論文／技術報告 · 2312.11805](https://arxiv.org/abs/2312.11805) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-1.py) |

## 2024

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [DeepSeekMoE · 16B](../models/deepseek-moe.md) | [論文／技術報告 · 2401.06066](https://arxiv.org/abs/2401.06066) | [模型實作](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base/blob/main/modeling_deepseek.py) | [原廠模型](https://huggingface.co/deepseek-ai/deepseek-moe-16b-base) | [Python](../examples/deepseek-moe.py) |
| [Qwen1.5 · 7B](../models/qwen-15.md) | [技術文章](https://qwenlm.github.io/blog/qwen1.5/) | [官方專案](https://github.com/QwenLM/Qwen3) | [原廠模型](https://huggingface.co/Qwen/Qwen1.5-7B) | [Python](../examples/qwen-15.py) |
| [Gemma · 7B](../models/gemma.md) | [論文／技術報告 · 2403.08295](https://arxiv.org/abs/2403.08295) | [模型實作](https://github.com/google-deepmind/gemma) | [原廠模型](https://huggingface.co/google/gemma-7b) | [Python](../examples/gemma.py) |
| [Grok-1 · 314B](../models/grok-1.md) | [版本公告](https://x.ai/news/grok-os) | [模型實作](https://github.com/xai-org/grok-1/blob/main/model.py) | [原廠模型](https://huggingface.co/xai-org/grok-1) | [Python](../examples/grok-1.py) |
| [Jamba · v0.1](../models/jamba.md) | [論文／技術報告 · 2403.19887](https://arxiv.org/abs/2403.19887) | [模型實作](https://huggingface.co/ai21labs/Jamba-v0.1/blob/main/modeling_jamba.py) | [原廠模型](https://huggingface.co/ai21labs/Jamba-v0.1) | [Python](../examples/jamba.py) |
| [Llama 3 · 8B](../models/llama-3.md) | [模型卡](https://huggingface.co/meta-llama/Meta-Llama-3-8B) | [模型實作](https://github.com/meta-llama/llama3/blob/main/llama/model.py) | [原廠模型](https://huggingface.co/meta-llama/Meta-Llama-3-8B) | [Python](../examples/llama-3.py) |
| [Phi-3 Mini · 4K](../models/phi-3.md) | [論文／技術報告 · 2404.14219](https://arxiv.org/abs/2404.14219) | [模型實作](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/blob/main/modeling_phi3.py) | [原廠模型](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct) | [Python](../examples/phi-3.py) |
| [DeepSeek-V2](../models/deepseek-v2.md) | [論文／技術報告 · 2405.04434](https://arxiv.org/abs/2405.04434) | [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/main/modeling_deepseek.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V2) | [Python](../examples/deepseek-v2.py) |
| [Mamba-2 · 2.7B](../models/mamba-2.md) | [論文／技術報告 · 2405.21060](https://arxiv.org/abs/2405.21060) | [模型實作](https://github.com/state-spaces/mamba/blob/main/mamba_ssm/modules/mamba2.py) | [原廠模型](https://huggingface.co/state-spaces/mamba2-2.7b) | [Python](../examples/mamba-2.py) |
| [Qwen2 · 7B](../models/qwen-2.md) | [論文／技術報告 · 2407.10671](https://arxiv.org/abs/2407.10671) | [官方專案](https://github.com/QwenLM/Qwen3) | [原廠模型](https://huggingface.co/Qwen/Qwen2-7B) | [Python](../examples/qwen-2.py) |
| [Gemma 2 · 9B](../models/gemma-2.md) | [論文／技術報告 · 2408.00118](https://arxiv.org/abs/2408.00118) | [模型實作](https://github.com/google-deepmind/gemma) | [原廠模型](https://huggingface.co/google/gemma-2-9b) | [Python](../examples/gemma-2.py) |
| [Llama 3.1 · 8B](../models/llama-31.md) | [論文／技術報告 · 2407.21783](https://arxiv.org/abs/2407.21783) | [模型實作](https://github.com/meta-llama/llama-models/blob/main/models/llama3/model.py) | [原廠模型](https://huggingface.co/meta-llama/Llama-3.1-8B) | [Python](../examples/llama-31.py) |
| [Qwen2.5 · 7B](../models/qwen-25.md) | [論文／技術報告 · 2412.15115](https://arxiv.org/abs/2412.15115) | [官方專案](https://github.com/QwenLM/Qwen3) | [原廠模型](https://huggingface.co/Qwen/Qwen2.5-7B) | [Python](../examples/qwen-25.py) |
| [OLMo 2 · 7B](../models/olmo-2.md) | [論文／技術報告 · 2501.00656](https://arxiv.org/abs/2501.00656) | [訓練框架](https://github.com/allenai/OLMo) | [原廠模型](https://huggingface.co/allenai/OLMo-2-1124-7B) | [Python](../examples/olmo-2.py) |
| [Llama 3.3 · 70B Instruct](../models/llama-33.md) | [模型卡](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [模型實作](https://github.com/meta-llama/llama-models/blob/main/models/llama3/model.py) | [原廠模型](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [Python](../examples/llama-33.py) |
| [Phi-4 · 14B](../models/phi-4.md) | [論文／技術報告 · 2412.08905](https://arxiv.org/abs/2412.08905) | [使用範例](https://github.com/microsoft/PhiCookBook) | [原廠模型](https://huggingface.co/microsoft/phi-4) | [Python](../examples/phi-4.py) |
| [DeepSeek-V3](../models/deepseek-v3.md) | [論文／技術報告 · 2412.19437](https://arxiv.org/abs/2412.19437) | [模型實作](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V3) | [Python](../examples/deepseek-v3.py) |
| [GPT-4o](../models/gpt-4o.md) | [系統卡 · 2410.21276](https://arxiv.org/abs/2410.21276) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-4o.py) |
| [OpenAI o1](../models/o1.md) | [系統卡 · 2412.16720](https://arxiv.org/abs/2412.16720) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/o1.py) |
| [Claude 3 Opus](../models/claude-3.md) | [模型卡](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-3.py) |
| [Claude 3.5 Sonnet](../models/claude-35.md) | [模型卡](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-35.py) |
| [Gemini 1.5 Pro](../models/gemini-15.md) | [論文／技術報告 · 2403.05530](https://arxiv.org/abs/2403.05530) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-15.py) |
| [Grok-2 Beta](../models/grok-2.md) | [版本公告](https://x.ai/news/grok-2) | [Python SDK](https://github.com/xai-org/xai-sdk-python) | — | [Python](../examples/grok-2.py) |
| [Gemini 2.0 Flash](../models/gemini-2.md) | [模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-2.py) |

## 2025

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [DeepSeek-R1](../models/deepseek-r1.md) | [論文／技術報告 · 2501.12948](https://arxiv.org/abs/2501.12948) | [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/main/modeling_deepseek.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-R1) | [Python](../examples/deepseek-r1.py) |
| [LLaDA · 8B Base](../models/llada.md) | [論文／技術報告 · 2502.09992](https://arxiv.org/abs/2502.09992) | [模型實作](https://github.com/ML-GSAI/LLaDA) | [原廠模型](https://huggingface.co/GSAI-ML/LLaDA-8B-Base) | [Python](../examples/llada.py) |
| [RWKV-7 · Goose 0.1B](../models/rwkv-7.md) | [論文／技術報告 · 2503.14456](https://arxiv.org/abs/2503.14456) | [模型實作](https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF/blob/main/modeling_rwkv7.py) | [原廠模型](https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF) | [Python](../examples/rwkv-7.py) |
| [Gemma 3 · 4B IT](../models/gemma-3.md) | [論文／技術報告 · 2503.19786](https://arxiv.org/abs/2503.19786) | [模型實作](https://github.com/google-deepmind/gemma) | [原廠模型](https://huggingface.co/google/gemma-3-4b-it) | [Python](../examples/gemma-3.py) |
| [Llama 4 Scout · 17B-16E](../models/llama-4.md) | [模型卡](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E) | [模型實作](https://github.com/meta-llama/llama-models/blob/main/models/llama4/model.py) | [原廠模型](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E) | [Python](../examples/llama-4.py) |
| [Qwen3 · 8B](../models/qwen-3.md) | [論文／技術報告 · 2505.09388](https://arxiv.org/abs/2505.09388) | [官方專案](https://github.com/QwenLM/Qwen3) | [原廠模型](https://huggingface.co/Qwen/Qwen3-8B) | [Python](../examples/qwen-3.py) |
| [Qwen3 · 235B-A22B](../models/qwen-3-moe.md) | [論文／技術報告 · 2505.09388](https://arxiv.org/abs/2505.09388) | [官方專案](https://github.com/QwenLM/Qwen3) | [原廠模型](https://huggingface.co/Qwen/Qwen3-235B-A22B) | [Python](../examples/qwen-3-moe.py) |
| [ERNIE 4.5 · 21B-A3B](../models/ernie-45.md) | [論文／技術報告](https://github.com/PaddlePaddle/ERNIE/blob/release/v1.5/docs/ERNIE_4_5_Technical_Report.pdf) | [訓練框架](https://github.com/PaddlePaddle/ERNIE) | [原廠模型](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-PT) | [Python](../examples/ernie-45.py) |
| [Kimi K2 · Base](../models/kimi-k2.md) | [論文／技術報告 · 2507.20534](https://arxiv.org/abs/2507.20534) | [模型實作](https://huggingface.co/moonshotai/Kimi-K2-Base/blob/main/modeling_deepseek.py) | [原廠模型](https://huggingface.co/moonshotai/Kimi-K2-Base) | [Python](../examples/kimi-k2.py) |
| [SmolLM3 · 3B](../models/smollm-3.md) | [技術文章](https://huggingface.co/blog/smollm3) | [訓練框架](https://github.com/huggingface/smollm) | [原廠模型](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) | [Python](../examples/smollm-3.py) |
| [LFM2 · 1.2B](../models/lfm-2.md) | [論文／技術報告 · 2511.23404](https://arxiv.org/abs/2511.23404) | [訓練框架](https://github.com/Liquid4All/liquid-finetune) | [原廠模型](https://huggingface.co/LiquidAI/LFM2-1.2B) | [Python](../examples/lfm-2.py) |
| [GLM-4.5](../models/glm-45.md) | [論文／技術報告 · 2508.06471](https://arxiv.org/abs/2508.06471) | [官方專案](https://github.com/zai-org/GLM-4.5) | [原廠模型](https://huggingface.co/zai-org/GLM-4.5) | [Python](../examples/glm-45.py) |
| [gpt-oss · 20B](../models/gpt-oss-20b.md) | [模型卡 · 2508.10925](https://arxiv.org/abs/2508.10925) | [模型實作](https://github.com/openai/gpt-oss/blob/main/gpt_oss/torch/model.py) | [原廠模型](https://huggingface.co/openai/gpt-oss-20b) | [Python](../examples/gpt-oss-20b.py) |
| [gpt-oss · 120B](../models/gpt-oss-120b.md) | [模型卡 · 2508.10925](https://arxiv.org/abs/2508.10925) | [模型實作](https://github.com/openai/gpt-oss/blob/main/gpt_oss/torch/model.py) | [原廠模型](https://huggingface.co/openai/gpt-oss-120b) | [Python](../examples/gpt-oss-120b.py) |
| [DeepSeek-V3.1](../models/deepseek-v31.md) | [模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) | [模型實作](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) | [Python](../examples/deepseek-v31.py) |
| [Seed-OSS · 36B Base](../models/seed-oss.md) | [模型卡](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base) | [官方專案](https://github.com/ByteDance-Seed/seed-oss) | [原廠模型](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base) | [Python](../examples/seed-oss.py) |
| [Qwen3-Next · 80B-A3B](../models/qwen-3-next.md) | [技術文章](https://qwen.ai/blog?id=qwen3-next) | [官方專案](https://github.com/QwenLM/Qwen3.8) | [原廠模型](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct) | [Python](../examples/qwen-3-next.py) |
| [Qwen3-VL · 8B Instruct](../models/qwen-3-vl.md) | [論文／技術報告 · 2511.21631](https://arxiv.org/abs/2511.21631) | [官方專案](https://github.com/QwenLM/Qwen3-VL) | [原廠模型](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) | [Python](../examples/qwen-3-vl.py) |
| [MiniMax M2](../models/minimax-m2.md) | [版本公告](https://www.minimax.io/news/minimax-m2) | [官方專案](https://github.com/MiniMax-AI/MiniMax-M2) | [原廠模型](https://huggingface.co/MiniMaxAI/MiniMax-M2) | [Python](../examples/minimax-m2.py) |
| [Kimi Linear · 48B-A3B](../models/kimi-linear.md) | [論文／技術報告 · 2510.26692](https://arxiv.org/abs/2510.26692) | [模型實作](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct/blob/main/modeling_kimi.py) | [原廠模型](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct) | [Python](../examples/kimi-linear.py) |
| [DeepSeek-V3.2](../models/deepseek-v32.md) | [論文／技術報告 · 2512.02556](https://arxiv.org/abs/2512.02556) | [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-V3.2/blob/main/inference/model.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V3.2) | [Python](../examples/deepseek-v32.py) |
| [Mistral Large 3 · 675B](../models/mistral-large-3.md) | [技術文件](https://legal.mistral.ai/documents/Mistral%20Large%203%20-%20Technical%20Documentation%20for%20Downstream%20Providers.pdf) | [使用範例](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512) | [原廠模型](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512) | [Python](../examples/mistral-large-3.py) |
| [Nemotron 3 Nano · 30B-A3B](../models/nemotron-3-nano.md) | [論文／技術報告 · 2512.20848](https://arxiv.org/abs/2512.20848) | [模型實作](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/main/modeling_nemotron_h.py) | [原廠模型](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16) | [Python](../examples/nemotron-3-nano.py) |
| [OpenAI o3-mini](../models/o3-mini.md) | [系統卡](https://openai.com/index/o3-mini-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/o3-mini.py) |
| [GPT-4.5](../models/gpt-45.md) | [系統卡](https://openai.com/index/gpt-4-5-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-45.py) |
| [GPT-4.1](../models/gpt-41.md) | [版本公告](https://openai.com/index/gpt-4-1/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-41.py) |
| [OpenAI o3](../models/o3.md) | [系統卡](https://openai.com/index/o3-o4-mini-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/o3.py) |
| [OpenAI o4-mini](../models/o4-mini.md) | [系統卡](https://openai.com/index/o3-o4-mini-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/o4-mini.py) |
| [GPT-5 · ChatGPT system](../models/gpt-5.md) | [系統卡](https://openai.com/index/gpt-5-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-5.py) |
| [GPT-5.1](../models/gpt-51.md) | [系統卡](https://openai.com/index/gpt-5-system-card-addendum-gpt-5-1/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-51.py) |
| [GPT-5.2](../models/gpt-52.md) | [系統卡](https://openai.com/index/gpt-5-system-card-update-gpt-5-2/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-52.py) |
| [Claude 3.7 Sonnet](../models/claude-37.md) | [系統卡](https://assets.claude.com/9ff93dfa8f445c932415d335c88852ef47f1201e.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-37.py) |
| [Grok 3 Beta](../models/grok-3.md) | [版本公告](https://x.ai/news/grok-3) | [Python SDK](https://github.com/xai-org/xai-sdk-python) | — | [Python](../examples/grok-3.py) |
| [Gemini 2.5 Pro](../models/gemini-25.md) | [論文／技術報告 · 2507.06261](https://arxiv.org/abs/2507.06261) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-25.py) |
| [Claude Opus 4](../models/claude-4.md) | [系統卡](https://assets.claude.com/07b2a3f9902ee19fe39a36ca638e5ae987bc64dd.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-4.py) |
| [Grok 4](../models/grok-4.md) | [模型卡](https://spacexsi.com/safety/model-cards/grok-4) | [Python SDK](https://github.com/xai-org/xai-sdk-python) | — | [Python](../examples/grok-4.py) |
| [Claude Sonnet 4.5](../models/claude-45.md) | [系統卡](https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-45.py) |
| [Gemini 3 Pro](../models/gemini-3.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-3-pro/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-3.py) |

## 2026

| 模型與說明 | 文獻 | 原廠程式 | 權重 | 圖鑑示範 |
|---|---|---|---|---|
| [Kimi K2.5](../models/kimi-k25.md) | [論文／技術報告 · 2602.02276](https://arxiv.org/abs/2602.02276) | [模型實作](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/modeling_kimi_k25.py) | [原廠模型](https://huggingface.co/moonshotai/Kimi-K2.5) | [Python](../examples/kimi-k25.py) |
| [Nanbeige 4.1 · 3B](../models/nanbeige-41.md) | [論文／技術報告 · 2602.13367](https://arxiv.org/abs/2602.13367) | [使用範例](https://huggingface.co/Nanbeige/Nanbeige4.1-3B#quickstart) | [原廠模型](https://huggingface.co/Nanbeige/Nanbeige4.1-3B) | [Python](../examples/nanbeige-41.py) |
| [Qwen3.5 · 35B-A3B](../models/qwen-35.md) | [技術文章](https://qwen.ai/blog?id=qwen3.5) | [官方專案](https://github.com/QwenLM/Qwen3.8) | [原廠模型](https://huggingface.co/Qwen/Qwen3.5-35B-A3B) | [Python](../examples/qwen-35.py) |
| [Gemma 4 · 31B IT](../models/gemma-4.md) | [論文／技術報告 · 2607.02770](https://arxiv.org/abs/2607.02770) | [模型實作](https://github.com/google-deepmind/gemma) | [原廠模型](https://huggingface.co/google/gemma-4-31B-it) | [Python](../examples/gemma-4.py) |
| [Gemma 4 · 26B-A4B](../models/gemma-4-moe.md) | [論文／技術報告 · 2607.02770](https://arxiv.org/abs/2607.02770) | [模型實作](https://github.com/google-deepmind/gemma) | [原廠模型](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Python](../examples/gemma-4-moe.py) |
| [Qwen3.6 · 35B-A3B](../models/qwen-36.md) | [技術文章](https://qwen.ai/blog?id=qwen3.6-35b-a3b) | [官方專案](https://github.com/QwenLM/Qwen3.8) | [原廠模型](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | [Python](../examples/qwen-36.py) |
| [DeepSeek-V4 Pro](../models/deepseek-v4.md) | [論文／技術報告 · 2606.19348](https://arxiv.org/abs/2606.19348) | [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/inference/model.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) | [Python](../examples/deepseek-v4.py) |
| [MiniMax M3](../models/minimax-m3.md) | [方法論文 · 2606.13392](https://arxiv.org/abs/2606.13392) | [部分實作](https://github.com/MiniMax-AI/MSA) | [原廠模型](https://huggingface.co/MiniMaxAI/MiniMax-M3) | [Python](../examples/minimax-m3.py) |
| [Nanbeige 4.2 · 3B](../models/nanbeige-42.md) | [論文／技術報告 · 2607.22083](https://arxiv.org/abs/2607.22083) | [模型實作](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) | [原廠模型](https://huggingface.co/Nanbeige/Nanbeige4.2-3B) | [Python](../examples/nanbeige-42.py) |
| [Mistral Large 4 · 1T-A52B](../models/mistral-large-4.md) | [論文／技術報告](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf) | [使用範例](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B#vllm-recommended) | [原廠模型](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [Python](../examples/mistral-large-4.py) |
| [GLM-5.3](../models/glm-53.md) | [技術文章](https://z.ai/blog/glm-5.3) | [官方專案](https://github.com/zai-org/GLM-5) | [原廠模型](https://huggingface.co/zai-org/GLM-5.3) | [Python](../examples/glm-53.py) |
| [Qwen3.8 Flash Next](../models/qwen-38.md) | [論文／技術報告](https://github.com/QwenLM/Qwen4/blob/main/tech_report.pdf) | [官方專案](https://github.com/QwenLM/Qwen4) | [原廠模型](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [Python](../examples/qwen-38.py) |
| [Kimi K3](../models/kimi-k3.md) | [論文／技術報告](https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf) | [模型實作](https://huggingface.co/moonshotai/Kimi-K3/blob/main/modeling_kimi_k3.py) | [原廠模型](https://huggingface.co/moonshotai/Kimi-K3) | [Python](../examples/kimi-k3.py) |
| [Muse Spark Open · 816B](../models/muse-spark-open.md) | [模型卡](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [使用範例](https://github.com/meta-models/meta-oss-cookbook/blob/main/muse-spark/quickstart/README.md) | [原廠模型](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [Python](../examples/muse-spark-open.py) |
| [GLM-5.4](../models/glm-54.md) | [技術文章](https://z.ai/blog/glm-5.4) | [官方專案](https://github.com/zai-org/GLM-5) | [原廠模型](https://huggingface.co/zai-org/GLM-5.4) | [Python](../examples/glm-54.py) |
| [Kimi K3.1 Pro](../models/kimi-k31.md) | [技術文章](https://www.kimi.com/en/blog/kimi-k3-1-pro) | [部分實作](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/encoding_k3.py) | [原廠模型](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [Python](../examples/kimi-k31.py) |
| [Qwen4 · 35B-A3B](../models/qwen-4.md) | [模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [官方專案](https://github.com/QwenLM/Qwen4) | [原廠模型](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [Python](../examples/qwen-4.py) |
| [DeepSeek-V4.1 Flash 1214](../models/deepseek-v41.md) | [論文／技術報告 · 2609.19969](https://arxiv.org/abs/2609.19969) | [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/inference/model.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | [Python](../examples/deepseek-v41.py) |
| [MiniMax M3.1 Flash](../models/minimax-m31.md) | [技術文章](https://www.minimax.io/blog/minimax-m31f) | [部分實作](https://github.com/MiniMax-AI/MSA) | [原廠模型](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [Python](../examples/minimax-m31.py) |
| [Mistral 5 Nano Preview](../models/mistral-5-nano.md) | [模型卡](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | [模型實作](https://github.com/mistral/Mistral5-NemoChonk-Preview) | [原廠模型](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | [Python](../examples/mistral-5-nano.py) |
| [Mistral 5 Flash Preview](../models/mistral-5-flash.md) | [模型卡](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) | [模型實作](https://github.com/mistral/Mistral5-NemoChonk-Preview) | [原廠模型](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) | [Python](../examples/mistral-5-flash.py) |
| [GLM-5](../models/glm-5.md) | [論文／技術報告 · 2602.15763](https://arxiv.org/abs/2602.15763) | [官方專案](https://github.com/zai-org/GLM-5) | [原廠模型](https://huggingface.co/zai-org/GLM-5) | [Python](../examples/glm-5.py) |
| [DeepSeek-V4 Flash](../models/deepseek-v4-flash.md) | [論文／技術報告 · 2606.19348](https://arxiv.org/abs/2606.19348) | [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash/blob/main/inference/model.py) | [原廠模型](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) | [Python](../examples/deepseek-v4-flash.py) |
| [GPT-5.3 Codex](../models/gpt-53-codex.md) | [系統卡](https://openai.com/index/gpt-5-3-codex-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-53-codex.py) |
| [GPT-5.3 Instant](../models/gpt-53.md) | [系統卡](https://openai.com/index/gpt-5-3-instant-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-53.py) |
| [GPT-5.4](../models/gpt-54.md) | [系統卡](https://deploymentsafety.openai.com/gpt-5-4-thinking) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-54.py) |
| [GPT-5.5](../models/gpt-55.md) | [系統卡](https://openai.com/index/gpt-5-5-system-card/) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-55.py) |
| [GPT-5.6 Sol](../models/gpt-56.md) | [系統卡](https://deploymentsafety.openai.com/gpt-5-6) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-56.py) |
| [GPT-6 Astra](../models/gpt-6.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-astra) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-6.py) |
| [GPT-6 Sol](../models/gpt-6-sol.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-october) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-6-sol.py) |
| [GPT-6 Luna](../models/gpt-6-luna.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-october) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-6-luna.py) |
| [GPT-6.1 Sol](../models/gpt-61-sol.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-1-sol) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-61-sol.py) |
| [GPT-6.1 Terra](../models/gpt-61-terra.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-1-terra) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-61-terra.py) |
| [GPT-6.2 Astra](../models/gpt-62.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-62.py) |
| [GPT-6.2 Sol](../models/gpt-62-sol.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-62-sol.py) |
| [GPT-6.3 Astra](../models/gpt-63-astra.md) | [系統卡](https://deploymentsafety.openai.com/gpt-6-3-astra) | [Python SDK](https://github.com/openai/openai-python) | — | [Python](../examples/gpt-63-astra.py) |
| [Claude Opus 4.6](../models/claude-46.md) | [系統卡](https://assets.claude.com/0dd865075ad3132672ee0ab40b05a53f14cf5288.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-46.py) |
| [Gemini 3.1 Pro](../models/gemini-31.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-pro/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-31.py) |
| [Claude Opus 4.7](../models/claude-47.md) | [系統卡](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-47.py) |
| [Claude Opus 4.8](../models/claude-48.md) | [系統卡](https://assets.claude.com/0f0c97ad20d8005706296bd92aa1c27c6b2f4f61.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-48.py) |
| [Gemini 3.5 Flash](../models/gemini-35.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-3-5-flash/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-35.py) |
| [Claude Fable 5](../models/claude-fable-5.md) | [系統卡](https://assets.claude.com/2f9323abbcc4abe219577539efe19a623c9ca2bd.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-fable-5.py) |
| [Claude Opus 5](../models/claude-5.md) | [系統卡](https://assets.claude.com/b514064af1408018e64b1ad24e7d5e75850b4ffd.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-5.py) |
| [Gemini 3.8 Flash](../models/gemini-38.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-3-8-flash/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-38.py) |
| [Claude Opus 5.5](../models/claude-55.md) | [系統卡](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-55.py) |
| [Gemini 4 Argon](../models/gemini-4-argon.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-4-argon/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-4-argon.py) |
| [Claude Fable 5.2](../models/claude-fable-52.md) | [系統卡](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-fable-52.py) |
| [Gemini 4 Carbon](../models/gemini-4-carbon.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-4-carbon/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-4-carbon.py) |
| [Gemini 4 Neon](../models/gemini-4-neon.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-4-neon/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-4-neon.py) |
| [Gemini 4 Live](../models/gemini-4-live.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-4-audio) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-4-live.py) |
| [Grok 4.7](../models/grok-47.md) | [模型卡](https://spacexsi.com/safety/model-cards/grok-4-7) | [Python SDK](https://github.com/xai-org/xai-sdk-python) | — | [Python](../examples/grok-47.py) |
| [Claude Opus 5.6](../models/claude-opus-56.md) | [系統卡](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-opus-56.py) |
| [Claude Sonnet 5.6](../models/claude-sonnet-56.md) | [系統卡](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-sonnet-56.py) |
| [Gemini Helium](../models/gemini-helium.md) | [模型卡](https://deepmind.google/models/model-cards/gemini-helium/) | [Python SDK](https://github.com/googleapis/python-genai) | — | [Python](../examples/gemini-helium.py) |
| [Claude Haiku 5.5](../models/claude-haiku-55.md) | [系統卡](https://www.anthropic.com/claude-haiku-5-5-system-card) | [Python SDK](https://github.com/anthropics/anthropic-sdk-python) | — | [Python](../examples/claude-haiku-55.py) |
