# 實務篇　從架構讀到部署

[主圖鑑](../README.md) · [多模態](../multimodal/README.md) · [時間序列](../timeseries/README.md) · [EEG 專題](../timeseries/eeg.md)

**[下載離線工作台](https://raw.githubusercontent.com/ChiShengChen/LLM-Architecture-Atlas/main/practice/Atlas-Lab.html)**　·　[原始 HTML](Atlas-Lab.html)　·　[跨分冊比較表](crosswalk.csv)

下載 HTML 後在瀏覽器開啟。搜尋與容量估算都在本機執行。連往 GitHub 和作者文獻的連結需要網路。原始檔案頁可按 Download raw file。索引包含 152 筆語言、49 筆多模態、69 筆時序與生理訊號條目。跨冊重複的工作各有一個檢視角度。

| 你要決定什麼？ | 建議從這裡開始 |
|---|---|
| 哪些位置能互相傳遞資訊？ | [V3　架構分岔與數學推導](architecture.md) |
| 看似相同的設計能否被反例區分？ | [可執行的 GQA、RoPE、SSM、SPD 等實驗](mechanisms.py) |
| 訓練應該留哪些對照？ | [V4　資料、對齊、微調與壓縮](training.md) |
| 24 GiB 的機器能放多長？ | [容量與計算量公式](training.md) · [CLI](cost.py) |
| 換用預訓練權重值得嗎？ | [V5　權重實測](../bench/README.md) · [配對差異和時間](../bench/tables.md) |
| 換一個人或只給 8 個標記會怎樣？ | [V6　腦波跨人與校正](../bench/eeg.md) · [九種方法](../bench/eeg_tables.md) |
| 分數很好仍然可能出了什麼問題？ | [V7　壓力測試、洩漏與重作差距](../bench/failures.md) |
| 增加一組輸入會有幫助嗎？ | [V8　跨模態與多視角實驗](../alignment/README.md) |
| 多訓練幾步，還是加大模型？ | [V9　規模、資料量與計算預算](../scaling/README.md) |
| 同條件下各種方法表現如何？ | [V10　公開排行榜](../leaderboard/README.md) · [收錄與更新](../leaderboard/CONTRIBUTING.md) |

**在工作台重現排序反轉。** 開啟 HTML 的「實驗比較」，選 BCI IV-2a。將「跨人 0」依序切到「校正 32」和「本人訓練」，比較 EEGPT 與對數共變異數。工作台內嵌六組實測彙總，切換時不需網路。未測欄位保留空值。原始結果更新後執行 `python -m practice.build` 即可同步。

## 試算一個容易高估容量的例子

選 Nanbeige 4.2，使用 FP16 KV、單序列。將輸出設為 0，輸入由 4,096 改成 262,144。單份權重相同，每個位置在兩趟的狀態不同。快取從 704 MiB 變成 44 GiB。把權重改為 4 位元也不會移除這 44 GiB。計算假設和排除項目在工作台的展開說明裡。

```bash
python -m practice.build --check
python -m practice.cost llama-3 --context 4096 --weight-bits 4
python -m practice.mechanisms
python -m unittest discover -s tests -p test_practice.py
```

前兩行只需標準函式庫，後兩行沿用根目錄 PyTorch 環境。修改原始目錄後先重建三冊，再執行 `python -m practice.build`。計算器僅對已設定的權重與快取布局給估值，不從介面行為反推未公開參數。
