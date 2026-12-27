"""Small, inspectable time-series experiments. Python 3.10+, no downloads.

Each function isolates one design choice with synthetic data or shape arithmetic.
Unless identified in the description, dimensions and constants are illustrative.
"""
import argparse
from collections import Counter
import csv
import json
from math import ceil, cos, dist, exp, floor, pi, sin, sqrt
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def cases():
    with (ROOT / "catalog.tsv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def cosine(a, b):
    return sum(x*y for x, y in zip(a, b)) / sqrt(sum(x*x for x in a) * sum(y*y for y in b))


def softmax(scores):
    x = [exp(a - max(scores)) for a in scores]
    return [a/sum(x) for a in x]


def readout(keys, values):
    return sum(w*x for w, x in zip(softmax(keys), values))


def nearest(x, centers):
    return min(range(len(centers)), key=lambda i: abs(x-centers[i]))


def ts2vec():
    """從兩個視窗取出共同時間戳，對照直接對齊陣列的錯配數。"""
    a, b = range(6), range(2, 8)
    return dict(shared=sorted(set(a) & set(b)), index_errors=sum(i != j for i, j in zip(a, b)))


def patchtst():
    """每通道 512 點，長 16、步距 8、不補邊。計算單頭完整注意力矩陣的格數。"""
    n = 1 + (512 - 16)//8
    return dict(tokens=n, pairs=n*n, raw_pairs=512**2)


def moment():
    """遮住等差序列中間的 3，用雙向插值和只能看左邊的持平預測比較。"""
    left, right, truth = 2, 4, 3
    return dict(interpolation_error=abs((left+right)/2-truth), last_value_error=abs(left-truth))


def mantis():
    """若增強把振幅視為可忽略，兩個不同振幅的樣本會多接近？比較餘弦與距離。"""
    a, b = [0, 1, 0, -1], [0, 4, 0, -4]
    return dict(distance=dist(a, b), cosine=cosine(a, b))


def lagllama():
    """週期 24 小時的正弦波，對照兩種採樣下相同的延遲索引。"""
    def lag_value(steps, per_hour):
        return cos(2*pi*steps/(24*per_hour))
    return dict(hourly_24=lag_value(24, 1), half_hourly_24=lag_value(24, 2),
                half_hourly_48=lag_value(48, 2))


def timesfm():
    """原版 32 點輸入片段。對照 128 或 32 點輸出時，預測 300 點要回圈幾次。"""
    return dict(input_patches=512//32, calls_128=ceil(300/128), calls_32=ceil(300/32))


def chronos():
    """依歷史絕對值均值縮放，用五個等距中心示範量化、還原與飽和。"""
    scale = mean(map(abs, [-3, 1, 2]))
    centers = [-2, -1, 0, 1, 2]
    x = [0.4, 2.2, 8, 13]
    ids = [nearest(v/scale, centers) for v in x]
    return dict(raw=x, ids=ids, restored=[centers[i]*scale for i in ids])


def timer():
    """兩種同樣可能的下一段，平方誤差最小的條件均值會落在哪裡？"""
    paths = [[-2, -3], [2, 3]]
    center = list(map(mean, zip(*paths)))
    return dict(mse_optimum=center, in_support=center in paths)


def ttm():
    """同樣的 24 點視窗，檢查解析度提示能區分的實際時間跨度，按 24 個採樣區間計。"""
    return {f"step_{m}min_hours": 24*m/60 for m in (1, 15, 60)}


def bolt():
    """兩組兩步路徑逐步分布一致。比較各步最大值與整段和的最大值。"""
    def summarize(paths):
        return dict(marginals=list(map(sorted, zip(*paths))), max_total=max(map(sum, paths)))
    return dict(together=summarize([[0, 0], [2, 2]]), opposite=summarize([[2, 0], [0, 2]]))


def timemoe():
    """四位專家每次選兩位，檢查五個輸入的實際負載。"""
    logits = [[5, 4, 0, 1], [4, 3, 2, 1], [6, 1, 2, 0], [5, 4, 0, 1], [3, 2, 1, 0]]
    counts = Counter(i for row in logits for i in sorted(range(4), key=row.__getitem__)[-2:])
    return dict(load=[counts[i] for i in range(4)], active_per_input=2)


def timesfm25():
    """同一組十個預測誤差，把對稱區間拉寬，同時計算涵蓋率和全寬。"""
    errors = [-4, -2, -1, 0, 0, 0, 1, 2, 2, 5]
    return [dict(width=2*w, coverage=mean(abs(e) <= w for e in errors)) for w in (1, 2, 5)]


def sundial():
    """固定兩個起點，用歐拉法積分玩具速度場 v(x)=2−x，觀察步數影響。"""
    def flow(x, n):
        for _ in range(n):
            x += (2-x)/n
        return x
    return {str(n): [flow(x, n) for x in (-1, 1)] for n in (1, 4, 32)}


def tirex():
    """只保留一個遞迴記憶值。比較不同固定遺忘閘下，第一個脈衝在 50 步後的殘留。"""
    return {str(g): g**50 for g in (.8, .95, .99)}


def timers1():
    """由原版上下文與片段長度計算詞元數，另看公布的啟動參數占比，不能直接換算延遲。"""
    return dict(patches=11520//16, active_fraction=.75/8.3)


def moirai():
    """對兩組變量標籤做一對一改名，檢查同源／異源關係矩陣是否改變。"""
    def mask(ids):
        return [[int(i == j) for j in ids] for i in ids]
    m = mask([1, 1, 2, 2])
    return dict(same_source=m, renamed_equal=m == mask([7, 7, 0, 0]))


def moiraimoe():
    """用兩個片段的斜率與振幅做玩具路由。測同序列的不同片段有沒有走向不同專家。"""
    def route(x):
        return int(abs(x[-1]-x[0]) > max(map(abs, x))/2)
    return dict(expert_ids=[route(p) for p in ([4, 4, 4], [0, 2, 4], [4, 3, 4])])


def timerxl():
    """按變量優先展平。比較普通下三角遮罩與依實際時間產生的可見索引。"""
    seq = [(v, t) for v in range(2) for t in range(3)]
    i = 3
    return dict(query=seq[i], triangular=seq[:i+1], time_mask=[x for x in seq if x[1] <= seq[i][1]])


def tabpfn():
    """把週日、週一與週四編碼成週期特徵。週日和週一在圓上相鄰。"""
    def pos(d):
        return [sin(d*2*pi/7), cos(d*2*pi/7)]
    return dict(sun_mon=dist(pos(6), pos(0)), sun_thu=dist(pos(6), pos(3)))


def moirai2():
    """把零值和缺測都填為零，再加入可觀測旗標。"""
    x = [3, None, 0, 2]
    return dict(filled=[v or 0 for v in x], observed=[int(v is not None) for v in x])


def toto():
    """兩個零均值 Student-t 成分，固定尺度 1。少量厚尾成分如何改變總變異？"""
    def variance(df):
        return df/(df-2)
    return dict(light=variance(30), mixture=.9*variance(30)+.1*variance(3))


def chronos2():
    """只改變另一群的數值。讓第一條序列讀取同群平均，並對照取消分群。"""
    def project(x, groups):
        return mean(v for v, g in zip(x, groups) if g == groups[0])
    xs = [[1, 3, 4], [1, 3, 400]]
    return dict(grouped=[project(x, [0, 0, 1]) for x in xs], pooled=[mean(x) for x in xs])


def toto2():
    """預測 768 步，調整解碼區塊長度。每多一次回填就多一個預測接縫。"""
    return {str(b): dict(calls=ceil(768/b), joins=ceil(768/b)-1) for b in (96, 256, 768)}


def timesfm3():
    """三變量、每條 512 步。以 32 點輸入和 64 點輸出分塊，列出兩種注意力矩陣大小。"""
    n, c = 512//32, 3
    return dict(temporal=c*n*n, variate=n*c*c, output_blocks=ceil(150/64))


def t0():
    """在第 10 天預測第 11 天。以每個欄位實際發布時間建立可用清單。"""
    published = dict(holiday=1, forecast_weather=10, realized_weather=11, realized_demand=12)
    return dict(available=[k for k, t in published.items() if t <= 10],
                hidden=[k for k, t in published.items() if t > 10])


def chronos3():
    """中位數向外累加非負增量。檢查有序性，並展示排序仍可能漏掉真值。"""
    def side(sign, steps):
        out, q = [], 4
        for s in steps:
            q += sign*max(0, s)
            out.append(q)
        return out
    qs = side(-1, [1, 2])[::-1]+[4]+side(1, [-1, 2])
    return dict(quantiles=qs, ordered=qs == sorted(qs), covers_8=qs[0] <= 8 <= qs[-1])


def timeh2o():
    """在三個相鄰起點各監督四步。比較訓練標籤數與真正不同的時間戳數。"""
    targets = [t for start in (10, 11, 12) for t in range(start, start+4)]
    return dict(labels=len(targets), unique=len(set(targets)), multiplicity=list(Counter(targets).values()))


def bendr():
    """查詢與一個正例的相似度固定，逐步加入遠或近的干擾片段。"""
    return dict(far=softmax([2, -2])[0], near=softmax([2, 1.9])[0], both=softmax([2, -2, 1.9])[0])


def labram():
    """兩個相位不同的波。只把基頻振幅量化成碼時，會失去什麼？"""
    a, b = [1, 0, -1, 0], [0, 1, 0, -1]
    def code(x):
        fundamental = abs(complex(x[0]-x[2], x[3]-x[1]))
        return nearest(fundamental, [0, 1, 2, 3])
    return dict(codes=[code(a), code(b)], waveform_distance=dist(a, b))


def eegpt():
    """以均值當簡化教師，對照表示對齊與逐點重建兩種誤差。"""
    a, b = [1, -1, 1, -1], [-1, 1, -1, 1]
    return dict(alignment=(mean(a)-mean(b))**2, reconstruction=mean((x-y)**2 for x, y in zip(a, b)))


def cbramod():
    """19 電極乘 30 個片段。逐軸各算一張注意力圖，對照一張完全展平的圖。"""
    c, t = 19, 30
    return dict(full=(c*t)**2, by_axis=c*t*(c+t), tokens=c*t)


def neurolm():
    """三通道同一時刻相鄰排列。計算展平位置與實際時刻兩種距離。"""
    times = [0, 0, 0, 1, 1, 1]
    return [dict(indices=[a, b], order_gap=b-a, time_gap=times[b]-times[a]) for a, b in [(0, 2), (2, 3)]]


def brainomni():
    """固定位置，將方向向量反轉。用點積顯示方向性讀數的符號差異。"""
    field = [1, 2, 3]
    return [sum(a*b for a, b in zip(field, axis)) for axis in ([1, 0, 0], [-1, 0, 0])]


def reve():
    """把三維位置與時間拼接後，若未處理單位，公尺改成公分會怎樣？"""
    return {unit: dist([0]*4, [x, 0, 0, .5]) for unit, x in (("meters", .1), ("cm", 10))}


def luna():
    """同一個查詢讀一條高分訊號。新加的低分通道會分走多少權重？"""
    return {str(n): softmax([3]+[0]*(n-1))[0] for n in (2, 8, 64)}


def leaf():
    """固定兩個時間區域的特徵，只切換任務查詢讓注意力偏向不同區域。"""
    return dict(early=readout([2, 0], [3, -1]), late=readout([0, 2], [3, -1]))


def eegjepa():
    """在 4×4 格點遮住四格，計算仍能從四鄰取得幾條可見邊。"""
    def edges(mask):
        return sum(0 <= i < 4 and 0 <= j < 4 and (i, j) not in mask
                   for x, y in mask for i, j in [(x+1, y), (x-1, y), (x, y-1), (x, y+1)])
    return dict(block=edges({(1, 1), (1, 2), (2, 1), (2, 2)}),
                scattered=edges({(0, 1), (1, 3), (2, 0), (3, 2)}))


def mindeeg():
    """依官方 Base 範例計算形狀，對照逐秒詞元與整段池化輸出的元素數。"""
    c, seconds, hz, d = 3, 4, 200, 512
    return dict(input=[c, seconds*hz], token_shape=[c*seconds, d],
                elements=c*seconds*d, pooled_elements=d)


def brainomni2():
    """以通道位置作為注意力分數，比較同步換序、只換位置與移除通道。"""
    pos, x = [-1, 0, 1], [2, -1, 4]
    return dict(original=readout(pos, x), paired=readout(pos[::-1], x[::-1]),
                labels_only=readout(pos[::-1], x), missing=readout(pos[:-1], x[:-1]))


def clocs():
    """計算跨訓練與測試邊界重複出現的人數。"""
    ids = ["A", "A", "B", "B", "C", "C", "D", "D"]
    return dict(by_window=len(set(ids[::2]) & set(ids[1::2])),
                by_person=len(set(ids[:4]) & set(ids[4:])))


def heartbeit():
    """同一條曲線在兩種製圖速度下占幾個像素？固定每毫米四個像素。"""
    return {f"{v}_mm_s": round(.1*v*4) for v in (25, 50)}


def stmem():
    """遮掉相同數量的格子，檢查每條導程仍可見多少時間片段。"""
    def counts(mask):
        return [sum((ch, t) not in mask for t in range(4)) for ch in range(4)]
    return dict(one_lead=counts({(0, i) for i in range(4)}),
                one_time=counts({(i, 0) for i in range(4)}))


def ecgfm():
    """以同一波形做增益與移位增強，比較逐點餘弦。"""
    x = [0, 1, 4, -1, 0]
    return dict(gain=cosine(x, [2*v for v in x]), shift=cosine(x, x[1:]+x[:1]))


def ecgfounder():
    """兩個標記可同時成立。比較獨立 sigmoid 與互斥 softmax 的輸出。"""
    logits = [3, 3, -2]
    return dict(independent=[1/(1+exp(-x)) for x in logits], exclusive=softmax(logits))


def ecgjepa():
    """以區塊平均當潛在目標，檢查尖峰和平台的差異會不會保留。"""
    a, b = [0, 4, 0, 0], [1]*4
    return dict(raw_error=dist(a, b), latent_error=abs(mean(a)-mean(b)))


def merl():
    """兩條波形和兩份文字的玩具嵌入，打亂報告配對後重新計算檢索正確數。"""
    ecgs, texts = [[1, 0], [0, 1]], [[3, 1], [1, 2]]
    def hits(reports):
        return sum(max(range(2), key=lambda j: cosine(e, reports[j])) == i for i, e in enumerate(ecgs))
    return dict(paired=hits(texts), shuffled=hits(texts[::-1]))


def pulse_train(width, centers=(400, 1200, 2000)):
    """Illustrative pulses, sample index in milliseconds."""
    return [sum(exp(-((t-c)/width)**2) for c in centers) for t in range(2400)]


def heartlang():
    """每毫秒一點。三個等間隔合成脈衝，分別擷取峰距與中間一拍的半高寬。"""
    def features(w):
        x = pulse_train(w)
        peaks = [i for i in range(1, len(x)-1) if x[i] > .9 and x[i-1] < x[i] > x[i+1]]
        return dict(rr_ms=[b-a for a, b in zip(peaks, peaks[1:])],
                    fwhm_ms=sum(y >= .5 for y in x[800:1600]))
    return dict(narrow=features(25), wide=features(52))


def xecg():
    """在固定二維表示上做異或分類。窮舉小整數線性頭，再加入一項交互作用。"""
    data = [(a, b, int(a != b)) for a in (-1, 1) for b in (-1, 1)]
    grid = range(-2, 3)
    score = max(mean((a*x+b*y+c > 0) == z for x, y, z in data)
                for a in grid for b in grid for c in grid)
    return dict(linear_grid=score, interaction=mean((x*y < 0) == z for x, y, z in data))


def clef():
    """固定一個正例與兩個負例的分數，改變其中一個負例的權重，觀察正例機率。"""
    return {str(w): exp(2)/(exp(2)+w*exp(1.9)+exp(-1)) for w in (.25, 1, 2)}


def hubertecg():
    """固定區域特徵，小幅移動離線分群中心，數出重新指派的樣本。"""
    x = [0, .44, .51, .54, .8]
    a, b = [[nearest(v, centers) for v in x] for centers in ([0, 1], [0, 1.12])]
    return dict(before=a, after=b, changed=sum(i != j for i, j in zip(a, b)))


def ecgnat():
    """固定步距一、鄰域寬五、無降採樣。計算內部位置隨層數增加的感受野。"""
    return {str(layers): 1+layers*(5-1) for layers in (1, 2, 6)}


def biot():
    """以頻率格距 fs/N 比較固定點數與固定秒數切窗。"""
    return [dict(hz=fs, fixed_200_points=fs/200, fixed_one_second=fs/fs) for fs in (200, 500)]


def papagei():
    """把每個合成脈波延後 180 毫秒。間隔相同能否代表時間已對齊？"""
    peaks = [400, 1200, 2030]
    delayed = [x+180 for x in peaks]
    def intervals(p):
        return [b-a for a, b in zip(p, p[1:])]
    return dict(common_intervals=intervals(peaks) == intervals(delayed), time_error_ms=delayed[0]-peaks[0])


def sleepfm():
    """留出一種訊號，和其餘兩種的平均向量比對，再將其中一條換成其他時間。"""
    def score(x):
        return cosine([1, 0], list(map(mean, zip([1, .2], x))))
    return dict(aligned=score([1, -.2]), shifted=score([-1, 1]))


def clinical():
    """以 8 小時整夜、128 Hz 及無重疊的 5 秒切窗，估算單一通道的資料量。"""
    n = 8*3600*128
    return dict(samples=n, samples_per_block=128*5, blocks=n//640, embedding_width=128)


def panluna():
    """用感測器類型決定注意力分數。比較去掉一種訊號與保留空白占位的差異。"""
    return dict(all_sensors=readout([0, 1, 2], [1, 2, 3]), removed=readout([0, 1], [1, 2]),
                zero_filled=readout([0, 1, 2], [1, 2, 0]))


def lcm():
    """依 LCMv1 預設值切段。用單列映射檢查換序時，輸入欄位與權重需一起換。"""
    n = 22*(4*256//64)
    weights, sample = (1, -1, .5), (3, 1, 4)
    def mix(w, x):
        return sum(a*b for a, b in zip(w, x))
    return dict(tokens=n, masked=int(n*.75), visible=n-int(n*.75),
                signal=mix(weights, sample), wrong_order=mix(weights, sample[::-1]),
                remapped=mix(weights[::-1], sample[::-1]))


def actsnet():
    """一維等權類別原型。固定訓練支援集，對照把測試答案錯誤納入原型的影響。"""
    train = [[-1, 1], [2, 4]]
    query = 1.6
    def d2(groups):
        return [(query-mean(g))**2 for g in groups]
    return dict(train_only=d2(train), leaked_if_label_0=d2([train[0]+[query], train[1]]),
                leaked_if_label_1=d2([train[0], train[1]+[query]]))


def frontal():
    """兩群的類別間距相同。將第二群特徵整體加二，觀察來源閾值在目標群的表現。"""
    def accuracy(shift):
        return mean((x+shift > 0) == label for x, label in [(-2, 0), (-1, 0), (1, 1), (2, 1)])
    return dict(source=accuracy(0), shifted=accuracy(2))


def qeegnet():
    """用四維實振幅模擬兩量子位元。比較加入環形 CNOT 前後的 Z 期望值。"""
    def simulate(entangle):
        v = [1., 0., 0., 0.]
        def ry(bit, a):
            c, s = cos(a/2), sin(a/2)
            for i in range(4):
                if i & bit:
                    continue
                u, w = v[i], v[i | bit]
                v[i], v[i | bit] = c*u-s*w, s*u+c*w
        ry(2, pi/3)
        ry(1, pi/4)
        if entangle:
            v[2], v[3] = v[3], v[2]
            v[1], v[3] = v[3], v[1]
        ry(2, .4)
        ry(1, -.3)
        assert abs(sum(a*a for a in v)-1) < 1e-12
        return [sum((-1 if i & bit else 1)*a*a for i, a in enumerate(v)) for bit in (2, 1)]
    return dict(independent=simulate(False), ring=simulate(True))


def museeeg():
    """將整組向量旋轉 90 度。內部兩兩相似度相同，跨模態逐筆配對會怎樣？"""
    stim = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    eeg = [(-y, x) for x, y in stim]
    def gram(vectors):
        return [[cosine(a, b) for b in vectors] for a in vectors]
    hits = sum(max(stim, key=lambda y: cosine(x, y)) == match for x, match in zip(eeg, stim))
    return dict(same_gram=gram(eeg) == gram(stim), correct_pairs=hits, n=len(stim))


def psychogundam():
    """只處理離線標籤。連續三窗一致才接受，計算拒絕短暫雜訊所增加的延遲。"""
    outputs = ["A", "B", "A", "B", "B", "B", "C"]
    accepted = [(i, label) for i, label in enumerate(outputs)
                if i >= 2 and len(set(outputs[i-2:i+1])) == 1]
    return dict(outputs=outputs, accepted_at_zero_based_index=accepted, extra_windows=2)


def qeegcross():
    """合成三任務的兩模型準確率。平均提升是否代表每個任務都進步？"""
    base = [.6, .7, .8]
    new = [.68, .66, .81]
    diff = [(b-a)*100 for a, b in zip(base, new)]
    return dict(delta_pp=diff, average_pp=mean(diff), all_improved=min(diff) > 0)


def qmcl():
    """比較溫度縮放對檢索第一名和正確目標機率的影響，正確的是第二項。"""
    scores = [.80, .77, .15]
    def probe(scale):
        p = softmax([s*scale for s in scores])
        return dict(top_index=p.index(max(p)), target_probability=p[1])
    return dict(scale_1=probe(1), scale_20=probe(20))


def necomimi():
    """將兩張同類刺激投影至同一個類別中心。比較粗分類和同類內檢索。"""
    stim = [[1, .4], [1, -.4], [-1, .4], [-1, -.4]]
    prior = [[x, 0] for x, _ in stim]
    pred = [max(stim, key=lambda v: cosine(p, v)) for p in prior]
    return dict(category_hits=sum(a[0] == b[0] for a, b in zip(pred, stim)),
                exact_hits=sum(a == b for a, b in zip(pred, stim)), n=len(stim))


def eegtextcn():
    """讓前文強烈偏向同一個候選字。換掉訊號後，答案和正解機率是否同時改變？"""
    def decode(signal):
        p = softmax([3+signal, -signal])
        return dict(top_index=p.index(max(p)), target_probability=p[0])
    return dict(matched=decode(1), blank=decode(0), mismatched=decode(-1))


def covariance(rows):
    """Sample covariance, one row per channel, one column per timestamp."""
    centered = [[x-mean(r) for x in r] for r in rows]
    return [[sum(x*y for x, y in zip(a, b))/(len(a)-1) for b in centered] for a in centered]


def spdeeg():
    """在同一窗內同步打亂三個通道的時間點。量測波形距離和共變異數的變化。"""
    x = [[1, 2, 1, 0, -1, -2, -1, 0], [2, 1, 0, -1, 0, 0, -2, 0], [0, 0, -1, 1, 0, 2, -1, 0]]
    order = [2, 6, 0, 5, 7, 4, 1, 3]
    y = [[r[i] for i in order] for r in x]
    delta = max(dist(p, q) for p, q in zip(covariance(x), covariance(y)))
    return dict(waveform_l2=dist(sum(x, []), sum(y, [])), max_row_l2=delta, cov=covariance(x))


def actsnet2():
    """在一維單位龐加萊球內，兩組同樣相距 0.05 的點，雙曲距離如何改變？"""
    from math import atanh
    def gap(a, b):
        return 2*abs(atanh(a)-atanh(b))
    return dict(near_center=gap(0, .05), near_boundary=gap(.9, .95))


def grn(tokens, gamma, beta, adaptive=True):
    """Test the GRN bridge before positional encoding. Array order is time by feature."""
    norms = [sqrt(sum(v*v for v in col)) for col in zip(*tokens)]
    relative = [v/(mean(norms)+1e-6) if adaptive else 1 for v in norms]
    return [[x*(1+g*r)+b for x, g, r, b in zip(row, gamma, relative, beta)] for row in tokens]


def ctgrn():
    """固定兩個通道及增益，比較恆等初始化、逐試次正規化和等參數仿射層。"""
    x = [[3, 0], [4, 1]]
    return dict(identity=grn(x, [0, 0], [0, 0]), grn=grn(x, [.1, .1], [0, 0]),
                affine=grn(x, [.1, .1], [0, 0], False))



PROBES = {f.__name__: f for f in (
    ts2vec, patchtst, moment, mantis, lagllama, timesfm, chronos, timer, ttm, bolt, timemoe,
    timesfm25, sundial, tirex, timers1, moirai, moiraimoe, timerxl, tabpfn, moirai2, toto,
    chronos2, toto2, timesfm3, t0, chronos3, timeh2o, bendr, labram, eegpt, cbramod, neurolm,
    lcm, brainomni, reve, luna, leaf, eegjepa, mindeeg, brainomni2, clocs, heartbeit, stmem, ecgfm,
    ecgfounder, ecgjepa, merl, heartlang, xecg, clef, hubertecg, ecgnat, biot, papagei,
    sleepfm, clinical, panluna,
    actsnet, frontal, qeegnet, museeeg, psychogundam, qeegcross, qmcl, necomimi, eegtextcn,
    spdeeg, actsnet2, ctgrn,
)}


def rounded(x):
    if isinstance(x, float):
        return round(x, 6)
    if isinstance(x, (list, tuple)):
        return [rounded(v) for v in x]
    if isinstance(x, dict):
        return {k: rounded(v) for k, v in x.items()}
    return x


def report(k):
    fn = PROBES[k]
    return dict(id=k, synthetic=True, probe=fn.__doc__, result=rounded(fn()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", nargs="?", choices=["all", *PROBES], default="all")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    if args.list:
        for row in cases():
            print(row["id"], row["name"], row["topic"], sep="\t")
        return
    for k in (PROBES if args.id == "all" else [args.id]):
        print(json.dumps(report(k), ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
