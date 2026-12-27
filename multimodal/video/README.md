# 鑰匙在哪個盒子裡？

[播放或下載 1080p 影片](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/multimodal/video/Multimodal-FM-zh-TW.mp4)　·　[繁體中文字幕](Multimodal-FM-zh-TW.srt)　·　[多模態綜述](../review.md)　·　[前集](../../video/README.md)

[![兩個盒子和一把鑰匙](cover.jpg)](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/multimodal/video/Multimodal-FM-zh-TW.mp4)

片長 1 分 54 秒。使用虛構聲線的 AI 合成華語旁白、原創合成配樂、手工編排的向量動畫與繁中字幕。個別合成音節以字幕和下方文字為準。模型頁各附原始資料和程式。

## 00:00　模型看懂了哪一部分？

桌上有兩個盒子。一個紅色，一個藍色。現在，你把鑰匙放進了藍色的盒子。模型能從一堆照片裡，找到這張照片。但它能分清楚，鑰匙到底放進哪個盒子嗎？

**延伸閱讀**　整圖表示可能含有關係資訊，這一題要檢查它是否足以回答指定問題。

[CLIP](../models/clip.md)　·　[SigLIP](../models/siglip.md)

## 00:19　只換一個詞，答案會變嗎？

先試試看，把整張圖壓成一個向量。如果只留下有哪些東西，換個位置，分數還是一樣。另一種做法，是保留每一小塊的資訊。讓問題裡的每個詞，分別去找最像的區域。

**延伸閱讀**　圖塊比對保留局部資訊。逐詞取最大值時，各詞仍可能指向不同物件。

[ColPali](../models/colpali.md)

## 00:38　多少影像資訊能進入語言模型？

要讓模型開口回答，還得把影像接到語言模型。有些模型用固定數量的查詢，先整理畫面。也有模型，把每一小塊直接轉成一個詞元。保留更多細節的代價，是占用更多空間。

**延伸閱讀**　BLIP-2 用 32 個查詢。336 方圖的 LLaVA 1.5 取 576 個圖塊。位置數之比不能直接換成延遲。

[BLIP-2](../models/blip2.md)　·　[LLaVA 1.5 · 7B](../models/llava15.md)

## 00:57　聽到聲音的時候，畫面在哪裡？

現在，把照片換成一段影片。紅盒和藍盒先後打開。鑰匙掉下去的聲音，只響一次。如果把聲音往前挪一秒，答案就可能改變。所以除了看見和聽見，還得對準時間。

**延伸閱讀**　若視覺事件不變，移動聲響只改變時間對應。最近事件是示範規則，不能證明聲音來源。

[Qwen2.5-Omni](../models/qwen25omni.md)　·　[AV-HuBERT](../models/avhubert.md)

## 01:16　同一批訊號，可以怎麼讀？

同樣的原理，也能拿來理解腦波。一種方法，把腦波和任務的文字標籤放在一起比較。另一種方法，讓不同的感測器，共用一組查詢。前者要對準語意，後者要處理量測方式的差異。

**延伸閱讀**　LEAF 使用任務文字調節查詢。BrainOmni2 將不同配置讀成固定數量的潛在查詢，兩者使用的對齊目標不同。

[LEAF · v3](../models/leaf.md)　·　[BrainOmni2](../models/brainomni2.md)

## 01:35　怎麼驗證模型真的用到線索？

回到那把鑰匙。我們可以做三個小實驗。先遮住盒子，再把聲音挪開，最後換掉問題裡的顏色。每次只改一個地方，觀察答案有沒有跟著改變。這樣就能檢查，模型到底用了哪些線索。

**延伸閱讀**　關鍵區域遮蔽後可以回答證據不足。針對語意不變的干預，還要測答案是否維持穩定。

[Claude Opus 5.6](../models/opus56.md)　·　[GPT-6.3 Astra](../models/astra.md)　·　[Gemini Omni Flash](../models/geminiomni.md)
