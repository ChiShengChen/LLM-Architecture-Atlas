# 從 GPT-1 到 2026 年，什麼真正改變了？

[圖鑑首頁](../README.md) · [官方論文與程式](official.md) · [對照表](../data/comparison.csv) · [範圍與方法](method.md)

一個模型可以同時增加總參數、減少每步啟用參數，並讓長文快取變小。要看懂這件事，可以把推論拆成三個問題。某個位置能讀哪些過去資訊？每次要執行哪些參數？同一份權重或狀態會重用幾次？

## 一、先看加法，再看方塊名稱

[GPT-1](../models/gpt-1.md) 在殘差相加後正規化。[GPT-2](../models/gpt-2.md) 把 LayerNorm 移入分支入口，並加上最後一個 LayerNorm。[OLMo 2](../models/olmo-2.md) 提供第三種對照，先正規化分支輸出，再加回殘差。只看圖上的 LayerNorm 數量會把這三種做法混為一談。

| 形式 | 單一子層的抽象運算 | 主線上的改變 |
|---|---|---|
| Post-LN | $N(x+F(x))$ | 加法結果一起正規化 |
| Pre-LN | $x+F(N(x))$ | 主線保留直接相加 |
| 分支輸出正規化 | $x+N(F(x))$ | 先限制更新量的尺度 |
| 前後都正規化 | $x+N_2(F(N_1(x)))$ | 分別控制輸入與更新量 |

用完全相同的輸入改動最後一個 token。[GPT-1](../models/gpt-1.md) 的早期位置應維持不變。[BERT](../models/bert.md) 允許兩側資訊，早期表示可隨之改變。[T5](../models/t5.md) 要分成兩次測試，改動來源可影響解碼，改動未來目標不應影響過去輸出。程式的 `earlier_logit_change` 與 `source_effect` 對應這兩項。

## 二、模型大與快取大是兩個問題

對標準自回歸注意力，設批次為 $B$、保留位置數為 $T$、每個元素占 $b$ bytes。若 K、V 同寬且分開存放，單層快取為

$$M=2B T H_{kv} d_h b.$$

把所有實際保存歷史的呼叫逐一加總。若是局部視窗，該層的 $T$ 應改成 $\min(T,W)$。以下固定單批次、4,096 個位置及 FP16，不加記憶體對齊或其他張量。這是可重算的形狀估計。

| 檢查點 | 層 | KV 頭 | 頭寬 | 單層每位置 | 合計 MiB |
|---|---:|---:|---:|---:|---:|
| [Phi-3 Mini 4K](../models/phi-3.md) | 32 | 32 | 96 | 12,288 B | 1,536 |
| [Phi-4](../models/phi-4.md) | 40 | 10 | 128 | 5,120 B | 800 |
| [Llama 3 8B](../models/llama-3.md) | 32 | 8 | 128 | 4,096 B | 512 |
| [Qwen2 7B](../models/qwen-2.md) | 28 | 4 | 128 | 2,048 B | 224 |

Phi-4 有更多層，卻只需要這個口徑下 Phi-3 Mini 的約 52% KV 空間。可直接用下列程式驗算。

```python
from atlas import MODELS, kv_bytes

for key in ["phi-3", "phi-4", "llama-3", "qwen-2"]:
    c = MODELS[key]["config"]
    print(key, kv_bytes(c, 4096) * c["layers"] / 2**20, "MiB")
```

[DeepSeek-V3](../models/deepseek-v3.md) 的 MLA 另有儲存口徑。若只保存每個位置一份 512 維潛在內容與 64 維位置鍵，FP16 是 1,152 bytes。完整展開再快取則不同。這也是圖鑑沒有把設定中的相容欄位解讀成 128 份獨立 KV 的原因。

## 三、路由到底選了什麼？

| 案例 | 挑選的對象 | 可獨立測的失敗模式 |
|---|---|---|
| [Switch](../models/switch.md)、[Mixtral](../models/mixtral.md) | 某個 token 的前饋專家 | 專家負載是否集中 |
| [V3.2](../models/deepseek-v32.md)、[Qwen4](../models/qwen-4.md) | 一個查詢可以讀的歷史位置或區塊 | 正確證據是否進入候選 |
| [GPT-5 發表系統](../models/gpt-5.md) | 整個請求交給哪條服務路徑 | 困難題是否被分到過低預算 |

若專家數為 $N$，每次選 $k$ 個，另有常駐共享分支 $S$，可以把該位置的前饋更新寫成

$$u(x)=S(x)+\sum_{i\in\mathrm{TopK}(r(x),k)} p_i(x) E_i(x).$$

$k/N$ 只描述候選分支的選取比例。注意力、共享專家、嵌入、路由器和跨裝置傳輸仍有成本。對比 [gpt-oss 20B](../models/gpt-oss-20b.md) 與 [120B](../models/gpt-oss-120b.md) 時，兩者都選 4 個專家，但深度與候選庫不同。小型程式真正分派選到的資料列，並不包含分散式通訊。

<a id="loop"></a>
## 四、把 Nanbeige 4.2 的 22 與 44 拆開

[原始設定](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/config.json) 給出 `num_hidden_layers=22`、`num_loops=2`、`skip_loop_final_norm=false`。[實作](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) 在每趟末尾做正規化。把一次堆疊含這次正規化記為 $F_\theta$。

$$h_1=F_\theta(h_0),\quad h_2=F_\theta(h_1),\quad y=W_{\mathrm{out}}h_2.$$

若先把兩次呼叫分開寫成獨立參數 $\theta_1,\theta_2$，只在比較時令兩者相等，鏈鎖律給出

$$\nabla_\theta L(\theta,\theta)=\partial_1 L(\theta,\theta)+\partial_2 L(\theta,\theta).$$

[獨立實驗](../labs/loop_depth.py) 保留 22 個不同區塊、兩趟及 48 對 8 頭。主線、每頭與 FFN 寬度各縮小 32 倍。輸入輸出詞表改成 67。用 CPU 雙精度、種子 42 執行 `python labs/loop_depth.py`。

| 檢查 | 本次執行結果 |
|---|---:|
| 共用堆疊參數，不含外部嵌入、末端正規化及輸出頭 | 3,079,296 |
| 兩套獨立副本堆疊參數 | 6,158,592 |
| 兩種安排的區塊呼叫次數 | 都是 44 |
| 複製後的前向結果 | 一致 |
| 梯度和的最大絕對誤差 | 0，依浮點環境可有微差 |
| 只擾動副本第二趟的一個權重後，最大 logit 差異 | 約 0.00880 |

原模型 48 個查詢頭各寬 128，投影總寬 6,144，不能用 3,072 除以 48 反推。若每次呼叫分開保存完整歷史，262,144 個位置、FP16、單批次下，單次呼叫需要 1 GiB，44 次合計 44 GiB。這是明列假設的快取估算，未含模型權重，沒有量測原模型的 GPU 用量。[GLM-5.4](../models/glm-54.md) 的[文字設定](https://huggingface.co/zai-org/GLM-5.4/blob/main/config.json) 給出 26 + 28 × 2 + 24 = 106 次主幹運算，其中 78 層有獨立權重。它只循環中間區段，還重用跨趟索引與 KV，因此不能照搬這個算法。

## 五、長序列的四條路

1. [Mistral 7B](../models/mistral.md) 保留附近的精確歷史。比較視窗內、剛好超出視窗、遠超視窗三組證據。
2. [Mamba](../models/mamba.md)、[RWKV](../models/rwkv-7.md) 把過去濃縮進遞迴狀態。插入反覆覆寫的同名鍵，檢查最後修訂是否被保留。
3. [Qwen3-Next](../models/qwen-3-next.md)、[Kimi K3.1](../models/kimi-k31.md) 交錯狀態更新與顯式讀回。分別移除顯式層、降低索引預算，記錄證據召回。
4. [DeepSeek-V4.1](../models/deepseek-v41.md) 從因果編碼結果提供全域記憶。改動未來 token 時，編碼和解碼兩邊都不能影響過去輸出。

[LLaDA](../models/llada.md) 還改變了生成方式。它重複處理仍被遮住的位置。這種多輪更新與同一次前向中的深度迴圈有不同的狀態和停止規則。

## 六、可比較的下一個實驗

選有可得權重的檢查點，先按基座與指令版分組。固定資料、提示、精度、硬體及生成上限，在 512、2,048、8,192 與更長位置分別測量。只比較共同支援的範圍，超出範圍保留空值。記錄首字時間、逐 token 延遲、峰值記憶體、證據召回和最終答案正確率。另建相同資訊、相同工具的黑箱比較，保留服務回傳型號、日期與使用量。

本版的實測涵蓋程式、形狀、可見性、路由、共享梯度與驗收器。以上真實檢查點和雲端比較是後續實驗設計，未產生排行榜。
