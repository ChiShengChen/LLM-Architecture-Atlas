# V3　同樣叫 Transformer，究竟交換了什麼？

[回到工作台](README.md) · [全部 270 筆分類 CSV](crosswalk.csv) · [可執行推導](mechanisms.py) · [原始文獻索引](../docs/official.md)

假設模型讀到一段四秒訊號和一段病歷摘要。把摘要整段換掉、把訊號各通道一起倒放、把兩條通道的名稱對調。三種修改分別測語言依賴、時間順序與空間身分。架構圖最有用的地方，是能預測哪一種改動會一路傳到輸出。

## 一　讀圖的四個問題

| 問題 | 例子 | 需要保留的對照 |
|---|---|---|
| 一個位置代表什麼？ | 子詞、圖塊、心搏、電極片段、整窗共變異數 | 固定原始時間或解析度後才改切片 |
| 它能讀誰？ | 因果歷史、雙向上下文、另一模態、遞迴狀態 | 擾動理應不可見的位置，逐層比對 |
| 損失要求保留什麼？ | 下一詞、遮罩波形、教師表示、配對關係、速度場 | 同骨幹與相同預算替換目標 |
| 每一步付哪些成本？ | KV 保存、狀態更新、專家派發、重複堆疊 | 固定有效長度、批次、精度與實際使用的 kernel |

[分類表](crosswalk.csv) 的 key 含分冊，避免把同名模型合併成單一結果。`representation` 記輸入或分段，`interaction` 記核心混合器，`objective_or_readout` 在未能確認訓練目標時記讀出。`compute` 是計算路徑提示，不是硬體量測。`evidence` 在主冊標示結構來源，在分冊標示可查到的程式類型。`介面` 保留未知內部。每筆可返回原頁與原始出處。單一主題欄只作導覽，例如一個模型可以同時用專家、稀疏注意力與參數重用。

## 二　設計如何分岔

箭頭表示可以依序比較的設計改動。年代看各條目的版本欄，沒有宣稱每個後繼都直接繼承前作權重。

```mermaid
flowchart TD
 A["序列表示"] --> B["GPT-1 因果"]
 A --> C["BERT 雙向"]
 A --> D["T5 編解碼"]
 B --> E["GPT-2 Pre-LN"]
 E --> F["Llama 3 群組共享 KV"]
 E --> G["Mixtral 前饋路由"]
 E --> H["Nanbeige 重用深度"]
 F --> I["MLA 壓縮內容"]
 C --> J["遮罩學習跨模態"]
 D --> K["Chronos 數值預測"]
 J --> L["EEGPT 教師對齊"]
 J --> M["CBraMod 分軸"]
 K --> N["Bolt 多步分位數"]
```

| 讀者困境 | 可比較的替代設計 | 劃清結論的實驗 |
|---|---|---|
| 記憶體受限，但不能失去遠端細節 | [GQA](../models/llama-3.md) 保留位置、[Mamba](../models/mamba.md) 壓進狀態、[混合模型](../models/jamba.md) 間隔讀回 | 等長度插入同名鍵，量最後更新的召回與快取 |
| 圖像詞元太多 | [CLIP](../multimodal/models/clip.md) 全局向量、[BLIP-2](../multimodal/models/blip2.md) 查詢、[LLaVA](../multimodal/models/llava15.md) 圖塊前綴 | 固定圖像，逐步縮小決定答案的區域 |
| 情境中一個數值離群 | [Chronos](../timeseries/models/chronos.md) 分桶、[Bolt](../timeseries/models/bolt.md) 分位數、[Sundial](../timeseries/models/sundial.md) 取樣 | 檢查尾端涵蓋率、寬度及整段總和 |
| 換掉電極或導程 | [LCM](../timeseries/models/lcm.md) 學習投影、[REVE](../timeseries/models/reve.md) 座標、[LUNA](../timeseries/models/luna.md) 查詢 | 同步換序、僅換名稱、刪除電極三種測試分開報 |
| 波形與文字同時到達 | [MERL](../timeseries/models/merl.md) 對齊、[NeuroLM](../timeseries/models/neurolm.md) 離散訊號碼、[LEAF](../timeseries/models/leaf.md) 任務查詢 | 固定文字換波形，保留空訊號及同人錯配 |

## 三　從張量推導資源與梯度

令批量為 $B$，長度 $T$，隱藏寬度 $d$，查詢頭 $H$，鍵值頭 $G$，頭寬 $p$。下式計主導乘加，記憶體只列會影響設計選擇的張量。

### 1　注意力與位置

每個查詢頭 $h$ 從一個群組 $g$ 讀取

$$S_h=Q_hK_g^\top/\sqrt p+M,\quad A_h=\mathrm{softmax}_{row}(S_h),\quad Y_h=A_h V_g.$$

$Q$ 為 $B\times H\times T\times p$，$K,V$ 把 $H$ 換成 $G$。MHA 取 $G=H$，MQA 取 1，[GQA](https://arxiv.org/abs/2305.13245) 介於兩者。每層保存 $2BTGp$ 個元素，但分數及加權的乘加仍約 $2BHT^2p$，因果三角可減半。物化所有分數會用 $BHT^2$ 個元素，分塊核心可以避免這筆暫存。MLA 改存低維內容與位置鍵，[推算例子](../docs/survey.md) 另列。

以橫列向量記反傳，$D=\partial L/\partial Y$。則 $\partial L/\partial V=A^\top D$，$\partial L/\partial A=DV^\top$。單列注意力機率 $a$ 的分數梯度為 $a\odot(u-\langle u,a\rangle)$，其中 $u$ 是上游梯度。共享的 K、V 要加總所屬頭的貢獻。單位置 softmax 的這個梯度恆為零，V 分支仍能更新，這是[單一 SPD token](../timeseries/models/spdeeg.md)值得留意的退化情況。

[RoPE](https://arxiv.org/abs/2104.09864) 對成對座標施加旋轉，$R_i^\top R_j=R_{j-i}$。共同平移不改變該點積，固定位置縮放和其他位置訊息另論。[ALiBi](https://arxiv.org/abs/2108.12409) 在因果可見處扣 $m_h(i-j)$，不需儲存完整偏置矩陣。旋轉和偏置都無法把已被硬遮罩排除的位置找回。

### 2　正規化、門控與路由

略去仿射參數，$\mathrm{RMS}(x)=x/r$，$r=\sqrt{x^\top x/d+\epsilon}$。雅可比為 $I/r-xx^\top/(d r^3)$。LayerNorm 先作用 $P=I-\mathbf{1}\mathbf{1}^\top/d$ 再做上述正規化，故忽略共同位移。Pre-LN 殘差雅可比含獨立的 $I$，Post-LN 在整段後乘正規化雅可比。這兩項開銷都是 $O(BTd)$。

對列向量 $x\in\mathbb R^d$，$a=W_gx,b=W_ux$ 展開到 $f$ 維，門控 $y=W_o(\phi(a)\odot b)$。SwiGLU 取 SiLU，GEGLU 取 GELU。若 $v=W_o^\top\nabla_y L$，則

$$\nabla_x L=W_g^\top(\phi'(a)\odot b\odot v)+W_u^\top(\phi(a)\odot v).$$

[門控 FFN](https://arxiv.org/abs/2002.05202) 每詞元約 $3df$ MAC，單路 GELU 約 $2df$。做等參數對照時，門控中間寬度可先取原寬度的 $2/3$ 再按硬體對齊。MoE 有 $N$ 個可選專家、每次選 $k$ 個，路由成本約 $dN$，門控專家成本約 $3kdf$。硬選擇的索引在排名交換處不可微。記錄每位專家收到的 token 數、溢出和交換流量，平均啟用比例看不出單一專家塞車。

### 3　狀態空間與線性注意力

對連續系統 $h'=Ah+Bu$，在長度 $\Delta$ 內固定輸入，得到

$$h_t=e^{\Delta A}h_{t-1}+\left(\int_0^\Delta e^{sA}ds\right)Bu_t.$$

積分形式允許奇異的 $A$。對角情形每步 $O(n)$ 更新 $n$ 個狀態，不含外部投影。從第 $t$ 步傳到初始狀態的梯度涉及轉移矩陣連乘。衰減太強就丟掉遠處的修改。[Mamba](https://arxiv.org/abs/2312.00752) 讓部分係數依輸入而變。

線性注意力累積 $S_t=S_{t-1}+\phi(k_t)v_t^\top$，再用 $\phi(q_t)^\top S_t$ 讀取。特徵寬 $r$、值寬 $p$ 時需 $rp$ 狀態及每步 $O(rp)$ 乘加。若採正規化版本，另存鍵向量和並除以對應點積。[程式](mechanisms.py) 用未正規化正核對照顯式下三角和，沒有假設它等於 softmax。

### 4　遮罩、對比、生成

- **教師預測**　$L=\|g_\theta(x_v)-\operatorname{sg}(f_\xi(x))\|^2$，student 端梯度為 $2J_g^\top(g-f)$。教師以 EMA 更新，停止梯度本身無法排除常數解。追蹤每維標準差、有效秩、相同與不同訊號距離。[LCM 的兩項目標](../timeseries/models/lcm.md) 和 [EEG-JEPA](../timeseries/models/eegjepa.md) 可對讀。
- **配對**　令 $Z=UV^\top/\tau$，$U,V$ 都是 $B\times d$。單向 InfoNCE 平均損失對 $Z$ 的梯度是 $(\mathrm{softmax}(Z)-I)/B$，成本 $O(B^2d)$。同人多個正例被當成負例會改變解讀。全部嵌入相同，損失就是 $\log B$。
- **擴散與流**　[DDPM](https://arxiv.org/abs/2006.11239) 的 $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$ 可用噪聲回歸。改以[直線流匹配](https://arxiv.org/abs/2210.02747) 時，另定 $x_0$ 為噪聲、$x_1$ 為資料，$x_t=(1-t)x_0+tx_1$，速度目標 $x_1-x_0$。每次模型呼叫成本乘實際呼叫次數。已知單一路徑速度的一步還原不能用來宣稱生成只需一步。
- **空間幾何**　令 $X$ 為 $C\times T$ 的去均值訊號，$S=XX^\top/(T-1)$。參考電極處理可能使 $S$ 降秩。用 $(1-\lambda)S+\lambda\,\mathrm{tr}(S)I/C$ 再取矩陣對數。共變異數需 $O(C^2T)$，特徵分解約 $O(C^3)$。比較 $\|\log S-\log R\|_F$ 時，上三角非對角項乘 $\sqrt 2$。仿射不變距離另用 $\|\log(S^{-1/2}RS^{-1/2})\|_F$，兩者一般不相等。共同反轉時間保持 $XX^\top$ 不變。

## 四　做一次可以推翻直覺的實驗

在根目錄跑 `python -m practice.mechanisms`。先猜改動會增加、減少或保留哪個量，再對照[原始數值](mechanisms.json)。預期共享頭展開、RoPE 同步移位、狀態掃描、線性核及時間反轉誤差在雙精度舍入範圍。若共同平移時改變了位置尺度，或只反轉其中一條波形，等式前提就消失了。

[下一章　從資料到部署](training.md)
