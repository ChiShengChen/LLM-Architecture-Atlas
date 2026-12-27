# 大語言模型的演變｜從 GPT-1 到 2026

[![播放大語言模型的演變](cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/video/LLM-Evolution-zh-TW.mp4)

**[觀看或下載 MP4](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/video/LLM-Evolution-zh-TW.mp4)**　·　[繁體中文字幕](LLM-Evolution-zh-TW.srt)　·　[回到模型圖鑑](../README.md)　·　[對照實驗](../docs/survey.md)

**3 分 50 秒，1080p，24 fps。** 影片有 12 個章節，點選下方時間可跳到本頁對應的解說。支援 MP4 章節的播放器可直接在影片內切換。

11 段採用 AI 合成的華語旁白。00:37–00:56 是兩題限時看圖練習，畫面顯示題目和答案，該段只有原創配樂與字幕。專有名詞和數字以畫面、字幕和下方原始資料為準。

| 時間 | 內容 | 代表模型 |
|---|---|---|
| [00:00](#ch00) | 22 層如何算出 44 次？ | [Nanbeige 4.2 · 3B](../models/nanbeige-42.md) |
| [00:17](#ch01) | GPT-1 如何預測下一個詞 | [GPT-1](../models/gpt-1.md) |
| [00:37](#ch02) | 看圖練習｜BERT 的填空與 GPT-2 的正規化 | [BERT Base · uncased](../models/bert.md)、[GPT-2 · small](../models/gpt-2.md) |
| [00:56](#ch03) | 從 GPT-3 的示範到 InstructGPT 的偏好學習 | [GPT-3 · 175B](../models/gpt-3.md)、[InstructGPT](../models/instructgpt.md) |
| [01:16](#ch04) | 如何共用 KV 快取 | [Llama 2 · 70B](../models/llama-2.md) |
| [01:36](#ch05) | Mixtral 怎麼挑出兩個專家 | [Mixtral · 8×7B](../models/mixtral.md) |
| [01:55](#ch06) | Phi-3 和 Phi-4 的快取算例 | [Phi-3 Mini · 4K](../models/phi-3.md)、[Phi-4 · 14B](../models/phi-4.md) |
| [02:15](#ch07) | 在長文裡找線索 | [DeepSeek-V3.2](../models/deepseek-v32.md) |
| [02:35](#ch08) | GPT-5 的系統路由 | [GPT-5 · ChatGPT system](../models/gpt-5.md) |
| [02:54](#ch09) | Nanbeige 重跑整個堆疊 | [Nanbeige 4.2 · 3B](../models/nanbeige-42.md) |
| [03:14](#ch10) | GLM-5.4 只重跑中段 | [GLM-5.4](../models/glm-54.md) |
| [03:33](#ch11) | 讀圖的三個問題 | 讀圖方法 |

<a id="ch00"></a>

## 00:00　22 層如何算出 44 次？

把「模型有幾層」拆成兩個數字。一個算有多少組獨立權重，另一個算一次前向傳播會用到幾次。影片先留下這個問題，到 02:54 再把每一步畫出來。

- **[Nanbeige 4.2 · 3B](../models/nanbeige-42.md)**　[論文／技術報告](https://arxiv.org/abs/2607.22083) · [模型實作](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) · [原廠設定](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/config.json) · [教學 Python](../examples/nanbeige-42.py)

<details><summary>查看本段字幕</summary>

- 00:00　只有 22 層的模型，怎麼能跑出 44 層的計算？
- 00:04　先把這個問題留到最後。
- 00:08　想像你問模型，鑰匙放在哪裡？
- 00:12　我們就跟著這句話，看它怎麼找出答案。

</details>

<a id="ch01"></a>

## 00:17　GPT-1 如何預測下一個詞

把「鑰匙在」的最後一個位置當作查詢。注意力用查詢 Q 和各位置的鍵 K 計算分數，遮住未來，經過 softmax 後用權重混合值 V。後續的層和輸出頭再給出下一個詞元的機率。中文詞組與權重是教學示意。

- **[GPT-1](../models/gpt-1.md)**　[論文／技術報告](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) · [模型實作](https://github.com/openai/finetune-transformer-lm/blob/master/train.py) · [教學 Python](../examples/gpt-1.py)

<details><summary>查看本段字幕</summary>

- 00:17　小安把鑰匙放進藍色盒子。鑰匙在⋯⋯
- 00:21　讀到這個「在」的時候，模型還看不到後面的答案。
- 00:26　它把當下的查詢，跟前面各個位置的鍵做比對。
- 00:31　再照分數分配權重，混合各處的資訊，預測下一個詞。

</details>

<a id="ch02"></a>

## 00:37　看圖練習｜BERT 的填空與 GPT-2 的正規化

BERT 在被遮住的位置看得到「放進」和「盒子」，能利用兩邊的線索。GPT-2 仍採因果遮罩。若把正規化記成 N，子層記成 F，GPT-1 的單一子層是 N(x + F(x))，GPT-2 改成 x + F(N(x))，堆疊後另加最終正規化。

- **[BERT Base · uncased](../models/bert.md)**　[論文／技術報告](https://arxiv.org/abs/1810.04805) · [模型實作](https://github.com/google-research/bert/blob/master/modeling.py) · [教學 Python](../examples/bert.py)
- **[GPT-2 · small](../models/gpt-2.md)**　[論文／技術報告](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · [模型實作](https://github.com/openai/gpt-2/blob/master/src/model.py) · [教學 Python](../examples/gpt-2.py)

<details><summary>查看本段字幕</summary>

- 00:37　遮住「藍色」之後，能從右邊的「盒子」找線索嗎？
- 00:41　可以。BERT 做遮罩填空時，左右兩邊都能讀。
- 00:45　GPT-2 仍然只讀當下和過去。找找看，LayerNorm 移到了哪裡？
- 00:50　它移到分支入口，原來的訊號就能直接加回來。

</details>

<a id="ch03"></a>

## 00:56　從 GPT-3 的示範到 InstructGPT 的偏好學習

示範可以放在兩個地方。GPT-3 在提示裡看到「紅色書包 → 紅色」後，可在權重固定時接續格式。InstructGPT 先用示範微調，接著用人類排序訓練獎勵模型，再以 PPO 更新策略。後者會改變模型參數。

- **[GPT-3 · 175B](../models/gpt-3.md)**　[論文／技術報告](https://arxiv.org/abs/2005.14165) · [Python SDK](https://github.com/openai/openai-python) · [教學 Python](../examples/gpt-3.py)
- **[InstructGPT](../models/instructgpt.md)**　[論文／技術報告](https://arxiv.org/abs/2203.02155) · [Python SDK](https://github.com/openai/openai-python) · [教學 Python](../examples/instructgpt.py)

<details><summary>查看本段字幕</summary>

- 00:56　如果只想知道顏色，可以先示範兩個例子。
- 01:00　GPT-3 能照格式接下去，過程中不必改權重。
- 01:05　後來，研究者先用人寫的示範微調，再請人比較兩個回答。
- 01:10　用這些偏好訓練獎勵模型，再用它的評分調整回答策略。

</details>

<a id="ch04"></a>

## 01:16　如何共用 KV 快取

鍵值快取讓生成下一個詞元時能重用舊的 K 和 V。分組查詢注意力（GQA）讓多個查詢頭共用一組鍵值。動畫簡化成 8 個查詢頭配 2 組鍵值。Llama 2 70B 有 64 個查詢頭和 8 個鍵值頭，每組服務 8 個查詢頭。

- **[Llama 2 · 70B](../models/llama-2.md)**　[論文／技術報告](https://arxiv.org/abs/2307.09288) · [模型實作](https://github.com/meta-llama/llama/blob/main/llama/model.py) · [教學 Python](../examples/llama-2.py)

<details><summary>查看本段字幕</summary>

- 01:16　每多寫一個詞，都得回頭參考前文。怎麼省下重算的時間？
- 01:20　把先前算好的鍵和值留下來，下次就能直接讀。
- 01:25　分組查詢注意力，讓好幾個查詢頭共用一組鍵和值。
- 01:30　圖中 8 份快取變成 2 份，8 個查詢頭都還在。

</details>

<a id="ch05"></a>

## 01:36　Mixtral 怎麼挑出兩個專家

Mixtral 8×7B 在每個專家層為每個詞元選 2 個前饋專家，再按權重合併輸出。換詞元時選擇也會改變。圖上的分數是示意，選 2/8 無法直接換算成整個模型的加速比。

- **[Mixtral · 8×7B](../models/mixtral.md)**　[論文／技術報告](https://arxiv.org/abs/2401.04088) · [模型實作](https://github.com/mistralai/mistral-inference) · [教學 Python](../examples/mixtral.py)

<details><summary>查看本段字幕</summary>

- 01:36　除了少存一點，有些計算也能跳過。
- 01:40　這一層有 8 個前饋網路，路由器替每個詞挑出 2 個。
- 01:45　兩個專家的結果加權合併。換一個詞，選擇也可能跟著變。
- 01:50　注意力還是要算，所以整個模型不會因此就快四倍。

</details>

<a id="ch06"></a>

## 01:55　Phi-3 和 Phi-4 的快取算例

固定單筆、4,096 個位置及 FP16，標準每層獨立快取的容量為 2 × 層數 × 位置數 × KV 頭數 × 頭寬 × 2 bytes。Phi-3 Mini 4K 用 32 × 32 × 96，得到 1,536 MiB。Phi-4 用 40 × 10 × 128，得到 800 MiB，約為前者的 52.1%。這只估算 KV 張量，未計權重、暫存和記憶體對齊。

- **[Phi-3 Mini · 4K](../models/phi-3.md)**　[論文／技術報告](https://arxiv.org/abs/2404.14219) · [模型實作](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/blob/main/modeling_phi3.py) · [原廠設定](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/blob/main/config.json) · [教學 Python](../examples/phi-3.py)
- **[Phi-4 · 14B](../models/phi-4.md)**　[論文／技術報告](https://arxiv.org/abs/2412.08905) · [使用範例](https://github.com/microsoft/PhiCookBook) · [原廠設定](https://huggingface.co/microsoft/phi-4/blob/main/config.json) · [教學 Python](../examples/phi-4.py)

<details><summary>查看本段字幕</summary>

- 01:55　現在拿兩個真的模型，算算看快取要占多少空間。
- 01:59　同樣讀 4,096 個位置，第一個模型有 32 層。
- 02:04　第二個增至 40 層，每層的鍵值頭從 32 個減到 10 個。
- 02:09　把每個頭的寬度也算進去，第二個模型只需要大約一半的快取。

</details>

<a id="ch07"></a>

## 02:15　在長文裡找線索

DeepSeek-V3.2 的索引器先對可讀的歷史位置打分，主要注意力再讀得分高的候選。影片縮成 64 選 4 展示。若「藍色」落選，這一步無法直接從該位置讀取顏色。模型仍可能從其他位置取得相同資訊。

- **[DeepSeek-V3.2](../models/deepseek-v32.md)**　[論文／技術報告](https://arxiv.org/abs/2512.02556) · [模型實作](https://huggingface.co/deepseek-ai/DeepSeek-V3.2/blob/main/inference/model.py) · [教學 Python](../examples/deepseek-v32.py)

<details><summary>查看本段字幕</summary>

- 02:15　如果鑰匙的線索藏在一本書裡，每次都細讀整本，代價很高。
- 02:19　有一種做法，是先讓輕量的索引器替過去的位置打分數。
- 02:24　只選出分數最高的幾個位置，再交給主要的注意力運算。
- 02:29　省下了計算，卻也多了一個風險。萬一線索一開始就被漏掉呢？

</details>

<a id="ch08"></a>

## 02:35　GPT-5 的系統路由

OpenAI 在 GPT-5 發表時描述的 ChatGPT 系統會依對話類型、難度、工具需求與使用者意圖等訊號選擇回答路徑。圖中兩個問題屬於教學情境。這些資訊不足以推算內部層數、注意力頭數或前饋專家數。

- **[GPT-5 · ChatGPT system](../models/gpt-5.md)**　[系統卡](https://openai.com/index/gpt-5-system-card/) · [Python SDK](https://github.com/openai/openai-python) · [發表時的系統分流](https://openai.com/index/introducing-gpt-5/) · [教學 Python](../examples/gpt-5.py)

<details><summary>查看本段字幕</summary>

- 02:35　前面看過兩種選擇。選專家，或是選資料。
- 02:39　GPT-5 發表時，還能看到另一種分工。
- 02:44　系統根據整個請求，決定要快速回答，還是花時間推理。
- 02:49　光靠這張系統圖，推不出模型裡有幾層。

</details>

<a id="ch09"></a>

## 02:54　Nanbeige 重跑整個堆疊

一趟含末端正規化的計算記為 F。先算 h₁ = F(h₀)，再算 h₂ = F(h₁)。兩次輸入不同，權重相同。設定中的 num_hidden_layers 為 22，num_loops 為 2，skip_loop_final_norm 為 false，因此堆疊共有 44 次層運算。這也說明為何不能直接把參數量乘二。

- **[Nanbeige 4.2 · 3B](../models/nanbeige-42.md)**　[論文／技術報告](https://arxiv.org/abs/2607.22083) · [模型實作](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) · [原廠設定](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/config.json) · [教學 Python](../examples/nanbeige-42.py)

<details><summary>查看本段字幕</summary>

- 02:54　回到開頭的問題。看這 22 層，第一趟跑完了。
- 02:58　把結果正規化，送回第一層，再走一次。
- 03:03　兩趟用的權重一模一樣，但送進去的資訊已經變了。
- 03:08　只存 22 層的權重，卻執行了 44 次層運算。

</details>

<a id="ch10"></a>

## 03:14　GLM-5.4 只重跑中段

GLM-5.4 的文字模型先算前段 26 層，共享的 28 層算兩趟，尾段再算 24 層。相異層數為 26 + 28 + 24 = 78，實際執行次數為 26 + 28 × 2 + 24 = 106。這兩個數字都無法單獨預測延遲。

- **[GLM-5.4](../models/glm-54.md)**　[技術文章](https://z.ai/blog/glm-5.4) · [官方專案](https://github.com/zai-org/GLM-5) · [原廠設定](https://huggingface.co/zai-org/GLM-5.4/blob/main/config.json) · [教學 Python](../examples/glm-54.py)

<details><summary>查看本段字幕</summary>

- 03:14　還有另一種設計，只讓中間那一段跑兩趟。
- 03:18　前段 26 層，中段 28 層跑兩次。
- 03:23　尾段再走 24 層。78 個獨立層共執行了 106 次。
- 03:28　重用權重可以省空間，第二趟的計算還是得做。

</details>

<a id="ch11"></a>

## 03:33　讀圖的三個問題

先沿著一個詞元畫出能讀的範圍，再列出必須留下的鍵值，最後區分有多少獨立層、每次選多少專家、哪些區段走過多次。比較不同模型時，也要把預訓練、後訓練、單次推論和服務分流分開。

[模型原始資料總表](../docs/official.md)　·　[研究方法與範圍](../docs/method.md)

<details><summary>查看本段字幕</summary>

- 03:33　下次看架構圖，試著順著一個詞，問三個問題。
- 03:37　它能讀到哪些線索？又得存下多少資訊？
- 03:41　為了回答，它用了哪些權重？各用了幾次？
- 03:45　沿著箭頭走一遍，就能看懂模型把算力花在哪裡。

</details>

---

本片依代表模型的發表年份編排，部分機制更早就已提出。注意力分數、路由分數及分詞均為教學示意。SDK 是供應商的介面套件。片中的服務分流以發表時的公開說明為準。

延伸觀看 [多模態基礎模型，鑰匙在哪個盒子裡？](../multimodal/video/README.md)
