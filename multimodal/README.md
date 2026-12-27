# 多模態基礎模型圖鑑

**49 個案例，2019–2026**　·　[回到語言模型圖鑑](../README.md)　·　[讀完整綜述](review.md)　·　[文獻與程式 CSV](index.csv)　·　[Python 實驗](demo.py)

[TinyCLIP 實測](../bench/README.md#圖文分數不動個案會動)　·　[逐類錯誤表](../bench/tables.md#圖文)

**看得見藍盒，也找得到鑰匙，模型就知道鑰匙在藍盒裡嗎？** 對圖庫搜尋、文件問答、語音助手和機器人，這句話其實是四種不同的測試。這裡選出八組代表案例，追蹤訊號怎麼變成可以比較、推理或生成的表示。

[![鑰匙在哪個盒子裡？多模態基礎模型動畫導讀](video/cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/multimodal/video/Multimodal-FM-zh-TW.mp4)

**[播放華語導讀，1 分 54 秒](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/multimodal/video/Multimodal-FM-zh-TW.mp4)**　·　[分章筆記與文字稿](video/README.md)　·　[繁中字幕](video/Multimodal-FM-zh-TW.srt)

## 從哪裡開始

| 想研究的問題 | 建議先讀 | 最容易漏掉的對照 |
|---|---|---|
| 找到頁面後，數字真的屬於同一列嗎？ | [CLIP](models/clip.md) → [ColPali](models/colpali.md) → [Qwen2-VL](models/qwen2vl.md) | 把兩列的數字對調，保留字詞 |
| 文字主幹怎麼讀影像？ | [Flamingo](models/flamingo.md) → [BLIP-2](models/blip2.md) → [LLaVA](models/llava15.md) → [Gemma 4 Unified](models/gemma4unified.md) | 分開計算感知端、語言端和額外記憶 |
| 是嘴形、聲音還是先後順序？ | [AV-HuBERT](models/avhubert.md) → [Qwen2.5-Omni](models/qwen25omni.md) → [Qwen3-Omni](models/qwen3omni.md) | 固定畫面，只改音軌時間 |
| 理解、生成和動作能否共用一套表示？ | [Janus-Pro](models/januspro.md) → [BAGEL](models/bagel.md) → [OpenVLA](models/openvla.md) → [π₀](models/pi0.md) | 單獨測重建、語意和動作誤差 |
| 換受試者、設備或指令後會發生什麼事？ | [MERL](models/merl.md) → [NeuroLM](models/neurolm.md) → [LEAF](models/leaf.md) → [BrainOmni2](models/brainomni2.md) | 分開檢驗語意轉移、感測器重排與缺失 |

## 用一個反例開始

在專案根目錄執行。多模態分冊只用 Python 3.10 以上的標準函式庫，無須 API 金鑰、GPU、下載權重或個案資料。

```bash
python multimodal/demo.py colpali
python multimodal/demo.py qwen25omni
python multimodal/demo.py brainomni2
python multimodal/demo.py --list
python multimodal/demo.py all > local-results.jsonl
```

第一個例子裡，兩張圖都有藍盒、紅盒和鑰匙。整圖平均時兩張都得 0.8165。逐詞取最高分時，鑰匙放錯盒子的那張反而勝出。[完整推導](review.md#binding) 說明空間關係如何改變排序。

每篇含獨立架構圖、機制、優缺點、建議對照、原始資料和可執行示範。[本機輸出](synthetic.jsonl) 全為合成實驗。原論文數字會附表號與設定，建議的真實資料實驗另列。SDK 是用戶端，第三方重作、部分實作與只有專案說明的情形各自標明。

## 如何使用這份索引

截至 2026 年 12 月 27 日，依能辨認的架構或評估差異選例。年份採該版本公開年份，預印本可能跨年。49 個條目包括同系列的不同設計、歷史方法與閉源服務，和主圖鑑 152 篇有重疊。表格依研究問題分組，同一案例只列一次。點模型名稱讀文章，點「圖」可開啟原尺寸 SVG。重建方式見[方法與檢查](method.md)。

## 詞、區域與對齊

同一張圖出現兩個杯子時，哪個區域對應到問句？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2019 | [ViLBERT](models/vilbert.md) · [圖](diagrams/vilbert.svg) | Two-way co-attention | [作者論文／報告](https://arxiv.org/abs/1908.02265) | [作者程式](https://github.com/jiasenlu/vilbert_beta) | `vilbert` |
| 2019 | [UNITER](models/uniter.md) · [圖](diagrams/uniter.svg) | Joint token sequence | [作者論文／報告](https://arxiv.org/abs/1909.11740) | [作者程式](https://github.com/ChenRocks/UNITER) | `uniter` |
| 2020 | [Oscar](models/oscar.md) · [圖](diagrams/oscar.svg) | Words + tags + regions | [作者論文／報告](https://arxiv.org/abs/2004.06165) | [作者程式](https://github.com/microsoft/Oscar) | `oscar` |

## 跨模態檢索

建立索引時，該存一個向量還是保留每個區塊？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2021 | [CLIP](models/clip.md) · [圖](diagrams/clip.svg) | L2-normalized vectors | [作者論文／報告](https://arxiv.org/abs/2103.00020) | [作者程式](https://github.com/openai/CLIP) | `clip` |
| 2022 | [LAION CLAP](models/clap.md) · [圖](diagrams/clap.svg) | Shared embedding space | [作者論文／報告](https://arxiv.org/abs/2211.06687) | [作者程式](https://github.com/LAION-AI/CLAP) | `clap` |
| 2023 | [SigLIP](models/siglip.md) · [圖](diagrams/siglip.svg) | Normalized vectors | [作者論文／報告](https://arxiv.org/abs/2303.15343) | [作者程式](https://github.com/google-research/big_vision) | `siglip` |
| 2023 | [ImageBind](models/imagebind.md) · [圖](diagrams/imagebind.svg) | Image-paired training | [作者論文／報告](https://arxiv.org/abs/2305.05665) | [作者程式](https://github.com/facebookresearch/ImageBind) | `imagebind` |
| 2024 | [ColPali](models/colpali.md) · [圖](diagrams/colpali.svg) | Multi-vector index | [作者論文／報告](https://arxiv.org/abs/2407.01449) | [作者程式](https://github.com/illuin-tech/colpali) | `colpali` |
| 2026 | [WeMM-Embedding-Omni](models/wemmomni.md) · [圖](diagrams/wemmomni.svg) | Query / candidate vectors | [作者論文／報告](https://arxiv.org/abs/2612.15097) | [作者程式](https://github.com/Tencent/WeMM-Embedding) | `wemmomni` |

## 視覺與語言的連接

哪一段運算花掉影像預算？哪些特徵能進入主幹？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2022 | [BLIP](models/blip.md) · [圖](diagrams/blip.svg) | Cross-attention in ITM / LM | [作者論文／報告](https://arxiv.org/abs/2201.12086) | [作者程式](https://github.com/salesforce/BLIP) | `blip` |
| 2022 | [Flamingo](models/flamingo.md) · [圖](diagrams/flamingo.svg) | Perceiver · 64 latents | [作者論文／報告](https://arxiv.org/abs/2204.14198) | [第三方重作](https://github.com/mlfoundations/open_flamingo) | `flamingo` |
| 2023 | [BLIP-2](models/blip2.md) · [圖](diagrams/blip2.svg) | Q-Former cross-attention | [作者論文／報告](https://arxiv.org/abs/2301.12597) | [作者程式](https://github.com/salesforce/LAVIS) | `blip2` |
| 2023 | [LLaVA 1.5 · 7B](models/llava15.md) · [圖](diagrams/llava15.svg) | MLP · 1024 to 4096 | [作者論文／報告](https://arxiv.org/abs/2310.03744) | [作者程式](https://github.com/haotian-liu/LLaVA) | `llava15` |
| 2024 | [Qwen2-VL · 7B](models/qwen2vl.md) · [圖](diagrams/qwen2vl.svg) | 2 × 2 patch merger | [作者論文／報告](https://arxiv.org/abs/2409.12191) | [系列程式](https://github.com/QwenLM/Qwen3-VL) | `qwen2vl` |
| 2024 | [Pixtral · 12B](models/pixtral.md) · [圖](diagrams/pixtral.svg) | Row breaks + image end | [作者論文／報告](https://arxiv.org/abs/2410.07073) | [推論程式](https://github.com/mistralai/mistral-inference) | `pixtral` |
| 2024 | [InternVL 2.5 · 8B](models/internvl25.md) · [圖](diagrams/internvl25.svg) | Pixel shuffle · 0.5 | [作者論文／報告](https://arxiv.org/abs/2412.05271) | [作者程式](https://github.com/OpenGVLab/InternVL) | `internvl25` |
| 2025 | [Qwen3-VL · 8B](models/qwen3vl.md) · [圖](diagrams/qwen3vl.svg) | 2 × 2 merger + DeepStack | [作者論文／報告](https://arxiv.org/abs/2511.21631) | [作者程式](https://github.com/QwenLM/Qwen3-VL) | `qwen3vl` |
| 2026 | [Kimi K2.5](models/kimi25.md) · [圖](diagrams/kimi25.svg) | Spatial merge + time pool | [作者論文／報告](https://arxiv.org/abs/2602.02276) | [模型原始碼](https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/modeling_kimi_k25.py) | `kimi25` |
| 2026 | [Gemma 4 · E2B](models/gemma4e2b.md) · [圖](diagrams/gemma4e2b.svg) | Projected inputs + text | [作者論文／報告](https://arxiv.org/abs/2607.02770) | [系列程式](https://github.com/google-deepmind/gemma) | `gemma4e2b` |
| 2026 | [Gemma 4 · 12B Unified](models/gemma4unified.md) · [圖](diagrams/gemma4unified.svg) | Linear projections + text | [作者論文／報告](https://arxiv.org/abs/2607.02770) | [系列程式](https://github.com/google-deepmind/gemma) | `gemma4unified` |
| 2026 | [Qwen4 · 35B-A3B](models/qwen4.md) · [圖](diagrams/qwen4.svg) | 2 × 2 spatial merger | [官方模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [官方專案與範例](https://github.com/QwenLM/Qwen4) | `qwen4` |

## 語音、影片與串流

聲音提前一秒，模型還能辨認同一件事嗎？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2022 | [AV-HuBERT](models/avhubert.md) · [圖](diagrams/avhubert.svg) | Time-aligned fusion | [作者論文／報告](https://arxiv.org/abs/2201.02184) | [作者程式](https://github.com/facebookresearch/av_hubert) | `avhubert` |
| 2022 | [Whisper](models/whisper.md) · [圖](diagrams/whisper.svg) | Decoder cross-attention | [作者論文／報告](https://arxiv.org/abs/2212.04356) | [作者程式](https://github.com/openai/whisper) | `whisper` |
| 2023 | [Video-LLaVA](models/videollava.md) · [圖](diagrams/videollava.svg) | Shared projection | [作者論文／報告](https://arxiv.org/abs/2311.10122) | [作者程式](https://github.com/PKU-YuanGroup/Video-LLaVA) | `videollava` |
| 2024 | [InternVideo2](models/internvideo2.md) · [圖](diagrams/internvideo2.svg) | Contrastive alignment | [作者論文／報告](https://arxiv.org/abs/2403.15377) | [作者程式](https://github.com/OpenGVLab/InternVideo) | `internvideo2` |
| 2025 | [Qwen2.5-Omni](models/qwen25omni.md) · [圖](diagrams/qwen25omni.svg) | TMRoPE interleaving | [作者論文／報告](https://arxiv.org/abs/2503.20215) | [作者程式](https://github.com/QwenLM/Qwen2.5-Omni) | `qwen25omni` |
| 2025 | [Qwen3-Omni](models/qwen3omni.md) · [圖](diagrams/qwen3omni.svg) | MoE Thinker | [作者論文／報告](https://arxiv.org/abs/2509.17765) | [作者程式](https://github.com/QwenLM/Qwen3-Omni) | `qwen3omni` |

## 圖像生成與統一模型

讀懂、重建和按照指令改圖需要相同的表示嗎？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2021 | [DALL·E](models/dalle.md) · [圖](diagrams/dalle.svg) | Text prefix + image codes | [作者論文／報告](https://arxiv.org/abs/2102.12092) | [部分實作](https://github.com/openai/DALL-E) | `dalle` |
| 2021 | [Latent Diffusion](models/ldm.md) · [圖](diagrams/ldm.svg) | Cross-attention | [作者論文／報告](https://arxiv.org/abs/2112.10752) | [作者程式](https://github.com/CompVis/latent-diffusion) | `ldm` |
| 2024 | [Stable Diffusion 3](models/sd3.md) · [圖](diagrams/sd3.svg) | Joint attention · MMDiT | [作者論文／報告](https://arxiv.org/abs/2403.03206) | [作者程式](https://github.com/Stability-AI/sd3-ref) | `sd3` |
| 2024 | [Chameleon](models/chameleon.md) · [圖](diagrams/chameleon.svg) | Interleaved vocabulary | [作者論文／報告](https://arxiv.org/abs/2405.09818) | [作者程式](https://github.com/facebookresearch/chameleon) | `chameleon` |
| 2025 | [Janus-Pro](models/januspro.md) · [圖](diagrams/januspro.svg) | Task-specific adapters | [作者論文／報告](https://arxiv.org/abs/2501.17811) | [作者程式](https://github.com/deepseek-ai/Janus) | `januspro` |
| 2025 | [BAGEL · 7B-MoT](models/bagel.md) · [圖](diagrams/bagel.svg) | Interleaved groups | [作者論文／報告](https://arxiv.org/abs/2505.14683) | [作者程式](https://github.com/ByteDance-Seed/Bagel) | `bagel` |

## 視覺語言動作模型

要預測一個離散動作，還是一段連續軌跡？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2024 | [OpenVLA · 7B](models/openvla.md) · [圖](diagrams/openvla.svg) | Concatenate + project | [作者論文／報告](https://arxiv.org/abs/2406.09246) | [作者程式](https://github.com/openvla/openvla) | `openvla` |
| 2024 | [π₀](models/pi0.md) · [圖](diagrams/pi0.svg) | Cross-stream attention | [作者論文／報告](https://arxiv.org/abs/2410.24164) | [作者程式](https://github.com/Physical-Intelligence/openpi) | `pi0` |

## 生醫圖像與電生理

訊號、文字、感測器位置，哪一項提供了新增資訊？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2023 | [BiomedCLIP](models/biomedclip.md) · [圖](diagrams/biomedclip.svg) | Shared embedding space | [作者論文／報告](https://arxiv.org/abs/2303.00915) | [模型卡與用法](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) | `biomedclip` |
| 2024 | [MERL · ECG](models/merl.md) · [圖](diagrams/merl.svg) | Projected embeddings | [作者論文／報告](https://arxiv.org/abs/2403.06659) | [作者程式](https://github.com/cheliu-computation/MERL-ICML2024) | `merl` |
| 2024 | [NeuroLM](models/neurolm.md) · [圖](diagrams/neurolm.svg) | EEG and text tokens | [作者論文／報告](https://arxiv.org/abs/2409.00101) | [作者程式](https://github.com/935963004/NeuroLM) | `neurolm` |
| 2025 | [BrainOmni](models/brainomni.md) · [圖](diagrams/brainomni.svg) | Sensor-aware features | [作者論文／報告](https://arxiv.org/abs/2505.18185) | [作者程式](https://github.com/OpenTSLab/BrainOmni) | `brainomni` |
| 2026 | [MedGemma 1.5 · 4B](models/medgemma15.md) · [圖](diagrams/medgemma15.svg) | Projected visual tokens | [官方模型卡](https://huggingface.co/google/medgemma-1.5-4b-it) | [官方範例](https://github.com/Google-Health/medgemma) | `medgemma15` |
| 2026 | [LEAF · v3](models/leaf.md) · [圖](diagrams/leaf.svg) | EEG Q-Former | [作者論文／報告](https://arxiv.org/abs/2509.24302v3) | [作者程式](https://github.com/Jiang-Muyun/LEAF) | `leaf` |
| 2026 | [BrainOmni2](models/brainomni2.md) · [圖](diagrams/brainomni2.svg) | Query-based spatial attention | [作者論文／報告](https://arxiv.org/abs/2612.34320) | [專案頁，未見實作](https://github.com/OpenTSLab/BrainOmni2) | `brainomni2` |

## 閉源服務的可觀察行為

無法查看權重時，怎麼設計可重現的外部對照？

| 年 | 文章與架構圖 | 主要機制或介面 | 文獻 | 程式或專案 | 實驗 ID |
|---|---|---|---|---|---|
| 2024 | [Gemini 1.5 Pro](models/gemini15.md) · [圖](diagrams/gemini15.svg) | Long multimodal context | [作者論文／報告](https://arxiv.org/abs/2403.05530) | [官方 SDK](https://github.com/googleapis/python-genai) | `gemini15` |
| 2024 | [GPT-4o](models/gpt4o.md) · [圖](diagrams/gpt4o.svg) | Public I/O contract | [官方系統卡](https://arxiv.org/abs/2410.21276) | [官方 SDK](https://github.com/openai/openai-python) | `gpt4o` |
| 2026 | [Claude Opus 5.6](models/opus56.md) · [圖](diagrams/opus56.svg) | Document question | [官方發表文](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | [官方 SDK](https://github.com/anthropics/anthropic-sdk-python) | `opus56` |
| 2026 | [GPT-6.3 Astra](models/astra.md) · [圖](diagrams/astra.svg) | Multimodal request | [官方系統卡](https://deploymentsafety.openai.com/gpt-6-3-astra) | [官方 SDK](https://github.com/openai/openai-python) | `astra` |
| 2026 | [Gemini 4 Live](models/geminilive.md) · [圖](diagrams/geminilive.svg) | Live session | [官方模型卡](https://deepmind.google/models/model-cards/gemini-4-audio) | [官方 SDK](https://github.com/googleapis/python-genai) | `geminilive` |
| 2026 | [Gemini Omni Flash](models/geminiomni.md) · [圖](diagrams/geminiomni.svg) | Media conditions | [官方模型卡](https://deepmind.google/models/model-cards/gemini-omni-flash/) | [官方 SDK](https://github.com/googleapis/python-genai) | `geminiomni` |
| 2026 | [Nano Banana 3](models/nanobanana3.md) · [圖](diagrams/nanobanana3.svg) | Edit request | [官方模型卡](https://deepmind.google/models/model-cards/nano-banana-3/) | [官方 SDK](https://github.com/googleapis/python-genai) | `nanobanana3` |
