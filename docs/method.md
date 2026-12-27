# 方法、來源與可重現性

[圖鑑](../README.md) · [比較導讀](survey.md) · [原始清單](../data/models.json)

## 官方資料與版本

[逐版索引](official.md) 和模型頁從 `data/models.json` 的 `official` 欄位產生。`publication` 優先對應當版原始論文、技術報告或作者指定的家族報告。若原廠只發布系統卡、模型卡、技術文章、文件或公告，就列出實際類型。方法論文只解釋個別機制。額外的基座、系列論文及對照實作放在 `more`。文獻年代可以晚於模型初次發布。

`code` 區分模型實作、特定算子、訓練框架、官方專案、使用範例與 SDK。不同版本可能共用專案，原作者只給部署指令時連到原廠用法。SDK 是供應商的用戶端，歷史端點可能已停用。`weights` 另列檢查點，標明原廠或託管／轉換版。需要同意授權或登入的下載仍須依發布者要求辦理。模型頁另保留規格設定和其他查核來源。

例子可對照 [DeepSeek-R1](../models/deepseek-r1.md) 的 R1 原文與 V3 基座報告、[Qwen4](../models/qwen-4.md) 的當版模型卡與 3.8-Next 設計報告，以及 [GPT-6.3 Astra](../models/gpt-63-astra.md) 的系統卡與 SDK。若原廠 PDF 無法開啟，Claude 各版另附原廠索引。部分連結只能以原廠發布頁、索引或搜尋收錄的文件確認。程式測試檢查資料配對、類型、連結格式和輸出一致性，沒有登入受限頁面或下載權重。

## 資料邊界

截至 2026 年 12 月 27 日，抽樣對象是從 GPT-1 起，公開規格、訓練路線或使用介面有可辨識差異的語言模型。為對照因果預測，亦列入雙向編碼器、編碼器解碼器、遞迴及擴散模型。主圖鑑的多模態條目追蹤語言主幹與模態接入方式。[多模態分冊](../multimodal/README.md) 另比較視覺、影音、動作與生醫訊號，兩邊分開計數。[時間序列分冊](../timeseries/README.md) 聚焦預測、EEG、ECG 與跨訊號表示，另列前導方法及專項對照。分冊各有來源表，重疊工作以主要研究問題分開解讀。相同家族可能保留數個尺寸來形成有意義的對照。

| 欄位或標記 | 解讀 |
|---|---|
| spec | 以公開設定檔、模型卡或技術描述為主。原始 GPT-1、GPT-2 的部分數字來自 OpenAI Community 格式轉換。 |
| mirror | 部分尺寸取自具名社群轉換，搭配官方資料。這類資料對特定推論框架有效，不能直接視為原廠預設值。 |
| paper | GPT-3、PaLM 依論文或團隊說明，缺項不補。 |
| interface | 只畫可查到的系統介面、訓練流程或行為。未知層數、參數、頭數、專家和快取規格留白。 |
| limit | 原則上採設定的 max_position_embeddings、n_positions 等欄位。limit_type 為 reported 時採文件披露的量級，K/M 依原文尺度近似。歷史版本以當時規格為準。 |
| 位置值 | 可能包含 padding 偏移、延伸配置或軟體預留，與訓練長度、線上服務上限、有效檢索距離不同。 |
| 深度 | 一般為語言模型區塊數。雙塔分開列，重複堆疊以獨立層數乘趟數表示。混合架構的方塊代表排程，未必每一層都有圖上全部運算。 |
| Q、KV、head | 一般 MHA 的 KV 數等於 Q。只有規格符合時才從主幹寬度推算頭寬。混合層取顯式注意力分支。MLA 不把框架相容欄位當作實際壓縮後的 KV 頭數。 |
| ff | 門控時通常為單支中間寬度，MoE 為單專家寬度。Mamba 表示擴張寬度。 |
| vocab | 使用設定列數，可能含保留或填充列。不是詞典中的自然語言單詞數。 |
| 年份 | 以研究首發或所選版本首次公布年份分組。T5、BART 及 ALBERT 按預印本，Grok-1 對應 2024 年釋出的基座權重。 |
| 評析 | 優點與限制基於結構、使用條件及可設計的驗證方式，屬作者分析。沒有把廠商評分重述成實測。 |

各頁列直接來源。公開設定的主分支日後可能變動，`data/models.json` 保留本次採用的欄位值，並未鏡像模型或訓練資料。對照原始論文或模型卡與框架預設不一致時，以指定檢查點和頁面註記為準。部分門控、正規化和稀疏圖只畫功能關係，原作者的精確 kernel、數值上限、量化及硬體實作請查該版本原始碼。

## 程式讀法

1. [demo.py](../demo.py) 是統一入口。每個 [examples](../examples) 檔案可單獨啟動，從同一套底層函式取出該模型設定並執行檢查。
2. [layers.py](../atlas/layers.py) 有旋轉、GQA、門控、候選遮罩、專家派發、狀態掃描等。教學程式採用稠密張量，即使遮掉元素也不代表實際節省 FLOPs。專家則按選到的資料列分派。
3. [network.py](../atlas/network.py) 選擇代表週期。輸入 ID 和權重以亂數產生，主線寬 24、詞表 67。輸出形狀為批次、序列、詞表。縮小後的參數量包括教學輔助投影，不能外推實際模型參數。示意 FFN 省略部分偏置與精確啟動常數。一般位置縮放、相對分桶和視覺位置用簡化形式。
4. [interfaces.py](../atlas/interfaces.py) 使用 12 類合成檢查。每個 ID 有可重現的題目及反例。`positive_pass` 與 `negative_rejected` 只評估本地驗收器。任一時代都不會以較新的 API 冒充已下線的舊模型。
5. [loop_depth.py](../labs/loop_depth.py) 獨立驗證兩次共用參數的梯度。短範例採直接展開 KV，不提供長文效能估算。

<a id="results"></a>
## 離線執行紀錄

使用 Python 3.12.16 與 PyTorch 2.7.1+cpu。執行下列指令可在工作目錄另外產生兩個檔案，與 [demo-results.jsonl](../data/demo-results.jsonl) 和 [loop-depth.json](../data/loop-depth.json) 對照。

```bash
python demo.py all --length 12 --seed 7 > results.jsonl
python labs/loop_depth.py > loop.json
```

第一份檔案每行一個模型。先檢查 `id` 與 `kind`，再看對應的結果。隨機權重實驗可比較同一次前向中的形狀、分支、遮罩和擾動效應。介面測試只記錄離線合成案例，`dry_run_payload` 是預備請求。第二份檔案是教學尺寸下的梯度實驗與另行計算的全尺寸快取估計。不同環境可能產生小幅浮點差異，請以 [測試](../tests/test_atlas.py) 中的性質為準。

<a id="live"></a>
## 選用雲端請求

`python demo.py --list` 的 `[live]` 只表示附有依公開文件撰寫的單次請求程式。預設不送出。若自備合法 API 權限，可在本地環境設定下列對應變數，再明確附上 `--live`。這會向提供者傳送本專案短題，可能產生費用。模型可用性、權限和費率可能變更。沒有用實際帳號做付費測試。程式保留原始 JSON 回應，便於自行核對用量與模型識別碼。

| 供應商 | 本機環境變數 | 單次執行示例 | 文件 |
|---|---|---|---|
| OpenAI | OPENAI_API_KEY | `python demo.py gpt-63-astra --live` | [Responses](https://developers.openai.com/api/docs/guides/text) |
| Anthropic | ANTHROPIC_API_KEY | `python demo.py claude-opus-56 --live` | [Messages](https://platform.claude.com/docs/en/api/messages/create) |
| Google | GEMINI_API_KEY | `python demo.py gemini-helium --live` | [Interactions](https://ai.google.dev/gemini-api/docs/text-generation) |
| xAI | XAI_API_KEY | `python demo.py grok-47 --live` | [Quickstart](https://docs.x.ai/developers/quickstart) |

## 新增模型

修改 `data/models.json`，提供唯一 ID、名稱、年份、單一明確版本、來源、設計說明及取捨。`official.publication` 與 `official.code` 必須填入 `type`、`title`、`url`，另可附 `weights`、`more` 和版本備註 `note`。`kind` 決定圖的拓撲和教學算子。新類型請一併維護 `atlas/poster.py`、`atlas/guide.py`、相應的實作和測試。首頁前言在 `docs/intro.md.in`。重新執行 `python tools/build.py`，再使用 `--check` 驗證產物。若收錄數量改變，更新前言、測試基準和年度統計。

本圖鑑採用由下往上的神經網路示意慣例。版式靈感來自 Sebastian Raschka 的 LLM 架構比較圖。所有圖以本專案程式重新繪製，沒有收錄參考圖片、模型權重、受限資料或供應商商標圖檔。原始模型的授權條件依各自發布頁。
