"""49 deterministic CPU probes. No model weights, APIs or subject records.

The model IDs name ideas being illustrated. All input vectors and response
logs are constructed examples. See models/<id>.md for the scope of each probe.
"""
import argparse
import json
from math import cos, exp, log, log1p, pi, sin, sqrt
from statistics import mean


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def unit(a):
    norm = sqrt(dot(a, a))
    return [x / norm for x in a]


def softmax(row):
    ex = [exp(x - max(row)) for x in row]
    return [x / sum(ex) for x in ex]


def attend(queries, keys, values, scale=1.):
    """Attention with user-selected scale and no learned projections."""
    assert len(keys) == len(values)
    return [[dot(softmax([scale * dot(q, k) for k in keys]), col)
             for col in zip(*values)] for q in queries]


def match(a, b):
    return [[dot(unit(x), unit(y)) for y in b] for x in a]


def pool(a):
    return [mean(c) for c in zip(*a)]


def maxsim(q, d):
    return sum(max(row) for row in match(q, d))


def ce(scores):
    return mean(-log(softmax(row)[i]) for i, row in enumerate(scores))


def energy(xs):
    return mean(x*x for x in xs)


def vq(x, codes):
    return min(range(len(codes)), key=lambda i: abs(codes[i]-x))


def positions(size, patch, merge):
    if size % (patch*merge):
        raise ValueError("Use post-processor dimensions divisible by patch × merge")
    return (size // (patch*merge))**2


def vilbert():
    """雙向注意力分別讀取對方的值，兩路輸出長度由各自的查詢決定。"""
    regions = [[1, 0], [0, 1], [.4, .6]]
    words = [[1, 0], [0, 1]]
    return dict(word_reads=attend(words, regions, regions, 4),
                region_reads=attend(regions, words, words, 4))


def uniter():
    """用二乘二的等質量指派示範傳輸限制，兩個詞獨立挑最近區域會搶到同一格。"""
    cost = [[.1, .8], [.2, .3]]
    greedy = sum(min(row) for row in cost) / 2
    coupled = min(cost[0][i]+cost[1][1-i] for i in range(2)) / 2
    return dict(unconstrained=greedy, equal_mass_transport=coupled)


def oscar():
    """把圖像證據和偵測標籤等權合併，錯誤標籤能改變同一個詞的匹配結果。"""
    region, query = [.6, .4], [1, 0]
    score = lambda tag: dot(unit(pool([region, tag])), query)
    return dict(right_tag=score([1, 0]), wrong_tag=score([0, 1]))


def clip():
    """歸一化後做雙向配對，交換兩句描述再算一次平均交叉熵。較低表示指定配對更合理。"""
    def loss(captions):
        scores = [[5*x for x in r] for r in match([[1, 0], [0, 1]], captions)]
        return (ce(scores) + ce(list(zip(*scores)))) / 2
    text = [[1, .1], [.1, 1]]
    return dict(paired_loss=loss(text), swapped_loss=loss(text[::-1]))


def dalle():
    """四個灰階碼做最近鄰量化，觀察逐碼生成前已經損失多少資訊。"""
    x, codes = [.01, .13, .58, .88], [0, 1/3, 2/3, 1]
    ids = [vq(v, codes) for v in x]
    return dict(indices=ids, reconstruction_mse=energy([v-codes[i] for v, i in zip(x, ids)]))


def ldm():
    """固定潛碼與雜訊，用已知雜訊作理想去噪，再把估計偏移 0.1 觀察誤差。"""
    a, z, noise = .36, .75, -.8
    noisy = sqrt(a)*z+sqrt(1-a)*noise
    recover = lambda n: (noisy-sqrt(1-a)*n)/sqrt(a)
    return dict(clean=z, oracle=recover(noise), biased=recover(noise+.1))


def avhubert():
    """隱去中間音訊，以嘴形峰值預測二元叢集。改成延遲一格後，監督標記相同但線索改變。"""
    lip = [0, .2, 1, .3, 0]
    return dict(target=1, sync_id=vq(lip[2], [0, 1]), delayed_id=vq(lip[1], [0, 1]))


def blip():
    """用配對分數篩選候選圖說，算出保留率和正確描述的召回率。"""
    candidates = [(.92, True), (.36, True), (.28, False), (.77, False)]
    return {str(t): dict(kept=sum(s >= t for s, _ in candidates),
                         recall=sum(s >= t and ok for s, ok in candidates)/2)
            for t in (.3, .8)}


def flamingo():
    """固定文字殘差和視覺讀值，只改閘門。初始化為零時，視覺路徑對殘差沒有貢獻。"""
    from math import tanh
    visual = attend([[1]], [[1], [0]], [[.8], [-.2]], 3)[0][0]
    return {str(g): .2+tanh(g)*visual for g in (0, 1, -1)}


def whisper():
    """用半開區間切分 31 秒語音，對比不重疊與重疊 1 秒時是否有一窗能完整容納跨界詞。"""
    word = (29.8, 30.2)
    fits = lambda step: sum(t <= word[0] and word[1] <= t+30 for t in range(0, 31, step))
    return dict(nonoverlap=fits(30), overlap=fits(29))


def clap():
    """固定一次短聲響，加長背景。對比平均池化與取最佳窗的文字匹配分數，兩者是教學基線。"""
    event = [1, 0]
    def score(n):
        x = [event] + [[0, 1]]*(n-1)
        return dict(global_cosine=dot(unit(pool(x)), event), best_window=maxsim([event], x))
    return {str(n): score(n) for n in (2, 16, 128)}


def blip2():
    """以 32 個固定查詢交叉讀取不同長度的記憶。輸出長度不變，分數矩陣的元素數會變動。"""
    def read(n):
        kv = [[i/n, 1-i/n] for i in range(n)]
        q = [[i/31, 1-i/31] for i in range(32)]
        return dict(output=len(attend(q, kv, kv)), pairs=len(q)*n)
    return {str(n): read(n) for n in (256, 576)}


def siglip():
    """在相同正例後面加負例。單對 logistic 項固定，softmax 正例機率則依候選數變動。"""
    return {str(n): dict(pair_loss=log1p(exp(-2)), softmax_prob=softmax([2]+[-1]*n)[0])
            for n in (1, 8, 64)}


def biomedclip():
    """第三維代表面板字母的捷徑。移除後比較內容相符和版面相符兩個候選的名次。"""
    pages = [[1, 0, 0], [0, 1, 2]]
    return dict(with_letter=match([[1, 0, 3]], pages)[0],
                content_only=match([[1, 0, 0]], pages)[0])


def imagebind():
    """兩種感官與影像各差 45 度，互相卻可相差 90 度。檢查共同錨點能保證什麼。"""
    a, b, image = [1, 1], [1, -1], [1, 0]
    return dict(to_image=match([image], [a, b])[0], cross=dot(unit(a), unit(b)))


def llava15():
    """用 336 方圖的實際位置數，計算投影前後張量元素與含 128 個文字詞元的總長。"""
    n = positions(336, 14, 1)
    return dict(patches=n, in_elements=n*1024, out_elements=n*4096, sequence=n+128)


def videollava():
    """倒播同一組幀，平均值相同，時間差分的方向會反轉。"""
    x = [.1, .3, .7, .9]
    delta = lambda a: a[-1]-a[0]
    return dict(pooled=[mean(x), mean(x[::-1])], signed=[delta(x), delta(x[::-1])])


def gemini15():
    """把兩個線索放在序列兩端，比較局部視窗與完整上下文能否同時讀到它們。"""
    a = ["blue"] + ["filler"]*62 + ["key"]
    return {str(n): ["blue" in a[-n:], "key" in a[-n:]] for n in (8, 32, 64)}


def merl():
    """固定 ECG 向量，從簡短標籤換成帶有第二個特徵的描述，量同一組候選的餘弦差距。"""
    def margin(q):
        a, b = match([[.1, 1]], q)[0]
        return a-b
    return dict(short=margin([[1, 0], [-1, 0]]), expanded=margin([[1, 1], [-1, -1]]))


def sd3():
    """保留兩路不同的值投影，讓影像查詢同時讀到文字與自身，對照只讀自身。"""
    return dict(separate=attend([[1]], [[1]], [[.25]]),
                joint=attend([[1]], [[1], [2]], [[.25], [1.5]]))


def internvideo2():
    """固定等距取幀間隔，掃描不同起點，計算只有兩幀的事件有幾次能被看見。"""
    event = {9, 10}
    return {str(s): mean(bool(event.intersection(range(i, 24, s))) for i in range(s))
            for s in (1, 2, 4, 8)}


def gpt4o():
    """兩段人造聲音的字稿一樣、頻率走向相反。以過零次數檢查純文字會遺失的線索。"""
    tone = lambda f: [sin(2*pi*f*t/8000+.03) for t in range(800)]
    crossings = lambda a: sum(x*y < 0 for x, y in zip(a, a[1:]))
    change = crossings(tone(280))-crossings(tone(160))
    return dict(same_transcript=True, rising=change, falling=-change)


def chameleon():
    """交錯兩個文字與圖像區塊，顯示因果遮罩下各位置實際能讀到的圖像碼數。"""
    stream = "TTIIITTII"
    return dict(stream=stream, visible_images=[stream[:i+1].count("I") for i in range(len(stream))])


def openvla():
    """將示範分位界設為正負一，做 256 格均勻量化，觀察超出邊界時的飽和誤差。"""
    def error(x):
        idx = max(0, min(int((x+1)*128), 255))
        return abs(x-(-1+(idx+.5)/128))
    return dict(inside=error(.28), outside=error(1.5))


def colpali():
    """問題是藍盒裡有鑰匙嗎？三維依序表示藍、紅、鑰匙。分開找詞與找綁定後的局部特徵會得出不同結果。"""
    yes = [[1, 0, 1], [0, 1, 0]]
    no = [[1, 0, 0], [0, 1, 1]]
    def score(page):
        return dict(bag=dot(unit(pool(page)), unit([1, 0, 1])),
                    separate=maxsim([[1, 0, 0], [0, 0, 1]], page),
                    bound=maxsim([[1, 0, 1]], page))
    return dict(blue=score(yes), red=score(no), reordered=score(yes[::-1]))

def neurolm():
    """對兩個人造導程的片段量化，顯示不同輸入可能共享詞元，以及每個時間點的通道索引。"""
    x = [[-.88, .12], [-.82, .1], [.94, -.6]]
    ids = [[vq(u, [-1, 0, 1]) for u in row] for row in x]
    return dict(time_by_channel=ids, first_two_identical=ids[0] == ids[1])


def qwen2vl():
    """假設處理後方圖可整除步幅，比較 14 像素圖塊在 2 × 2 合併前後的數量。"""
    return {str(s): [positions(s, 14, 1), positions(s, 14, 2)] for s in (224, 448, 896)}


def pixtral():
    """假設最後一列以結束符取代換列符，等面積圖的開銷取決於列數。"""
    return {f"{h}x{w}": dict(patches=h*w//256, markers=h//16, total=h*w//256+h//16)
            for h, w in [(256, 512), (512, 256)]}


def pi0():
    """把三個時間點當成一整段動作，以歐拉法解 dx/dt = target − x。比較數值解與此玩具速度場的解析解。"""
    target = [1, .2, -.7]
    exact = [v*(1-exp(-1)) for v in target]
    def integrate(n):
        x = [0]*len(target)
        for _ in range(n):
            x = [a+(b-a)/n for a, b in zip(x, target)]
        return energy([a-b for a, b in zip(x, exact)])
    return {str(n): integrate(n) for n in (1, 4, 8)}


def internvl25():
    """計算四個高解析度分塊與加上縮圖的差別。先重排再投影，單純重排不減少標量數。"""
    n = positions(448, 14, 2)
    return dict(per_tile=n, four_tiles=4*n, with_thumbnail=5*n)


def januspro():
    """把左右亮度顛倒。示意語意路徑可忽略方向，逐位置離散碼仍可保留重建所需的順序。"""
    x = [.12, .91]
    return dict(means=[mean(a) for a in [x, x[::-1]]],
                codes=[[vq(v, [0, 1]) for v in a] for a in [x, x[::-1]]])


def qwen25omni():
    """紅盒於 0.5 秒打開，藍盒於 1.5 秒打開。按最近時間配對，將聲響提前一秒再計算。"""
    boxes = {"red": .5, "blue": 1.5}
    nearest = lambda t: min(boxes, key=lambda k: abs(boxes[k]-t))
    return dict(on_time=nearest(1.5), earlier=nearest(.5))


def bagel():
    """示範分組注意力。文字按因果順序，圖像組內可彼此讀取，但不可讀到後面的編輯問題。"""
    groups = [0, 1, 2, 2, 2, 3]
    return dict(groups=groups, visible=[[int(k <= q) for k in groups] for q in groups])


def sensor_mix(queries, coords, signal):
    return [a[0] for a in attend([[q] for q in queries], [[c] for c in coords],
                                 [[x] for x in signal], scale=3)]


def brainomni():
    """用座標加權整合人造導程。同步重排導程與位置保留讀值，僅顛倒位置會破壞配對。"""
    x, c = [.7, -.1, -.4], [-1, 0, 1]
    fuse = lambda y, p: dot(y, p)
    return dict(base=fuse(x, c), joint=fuse(x[::-1], c[::-1]), wrong=fuse(x, c[::-1]))


def qwen3omni():
    """對兩個玩具碼本的重建值做因果卷積。改動最後一幀再檢查較早的聲音有沒有改變。"""
    def decode(codes):
        z = [0]+[[0, 1][a]+[-.25, .25][b] for a, b in codes]
        return [.75*new+.25*prev for prev, new in zip(z, z[1:])]
    a = [(1, 0), (0, 1)]
    return dict(first=decode(a+[(1, 1)]), edited=decode(a+[(0, 0)]))


def qwen3vl():
    """取三層特徵做示意性的相加注入，對比若改用串接需要多少位置。省略轉換權重。"""
    n = positions(448, 16, 2)
    states = [0.0]*n
    for idx in [8, 16, 24]:
        states = [x+idx/24 for x in states]
    return dict(input=n, after_add=len(states), if_concatenated=n*4, first_value=states[0])


def medgemma15():
    """用 12 張人造切片中的一個亮點，掃描每隔三張取一張的不同起點，檢查可見性。"""
    x = [int(k == 7) for k in range(12)]
    return dict(all_slices=max(x), with_stride_3=[max(x[j::3]) for j in range(3)])


def kimi25():
    """在假設的等權時間池化中改變窗口，觀察單幀訊號的最大振幅。窗口非原廠預設。"""
    x = [0, 0, 1, 0, 0, 0, 0, 0]
    return {str(s): max(mean(x[j:j+s]) for j in range(0, len(x), s)) for s in (1, 2, 4)}


def gemma4e2b():
    """在 384 方圖、3 × 3 空間池化和音訊兩次步幅二的設定下分別算長度，忽略填補。"""
    return dict(visual_patches=positions(384, 16, 1), visual_pooled=positions(384, 16, 3),
                hypothetical_100_mel_frames=100//2//2)


def gemma4unified():
    """把 384 方圖和一秒 16 kHz 單聲道分段，分清楚每段的標量數與輸出的段數。"""
    return dict(image_scalars=48*48*3, image_patches=positions(384, 48, 1),
                samples_per_segment=16000*40//1000, segments_per_second=1000//40)


def leaf():
    """固定腦波片段，讓任務查詢改變片段權重，再與相同的候選標籤做比對。"""
    parts = [[1, .1], [.2, 1]]
    labels = [[1, 0], [0, 1]]
    out = attend(labels, parts, parts, scale=4)
    return dict(task_by_label=match(out, labels), signal_removed=match([pool(parts)]*2, labels))


def qwen4():
    """對比兩個設定檔的合併位置及額外中間層數。空清單不等於不使用圖像。"""
    n = positions(448, 16, 2)
    return {k: dict(positions=n, intermediate_rows=n*len(idx))
            for k, idx in [("qwen3vl", [8, 16, 24]), ("qwen4", [])]}


def wemmomni():
    """讓查詢同時帶圖和改色指令。用固定的候選索引，比較有無文字方向時的排序。"""
    pages = [[1, 1], [1, -1]]
    return dict(image_only=match([[1, 0]], pages), mixed=match([[1, 1], [1, -1]], pages))


def brainomni2():
    """用兩個固定查詢讀三個或兩個人造感測器。輸出長度不變，缺少導程仍可改變內容。"""
    q, x, c = [-1, 1], [1, .5, -.7], [-1, 0, 1]
    return dict(full=sensor_mix(q, c, x), shuffled=sensor_mix(q, c[::-1], x[::-1]),
                missing=sensor_mix(q, c[:2], x[:2]))


def opus56():
    """固定兩條曲線的高低，交換圖例。正確參照答案要變化，只背顏色的固定基線會失敗。"""
    curves = {"blue": .9, "red": .4}
    labels = [{"blue": "A", "red": "B"}, {"blue": "B", "red": "A"}]
    answers = [d[max(curves, key=curves.get)] for d in labels]
    return dict(targets=answers, constant_A_hits=answers.count("A"))


def astra():
    """用虛構四格答覆計算兩個模態的主效應。列是文字、欄是聲音，數值為指定答案出現比率。"""
    y = [[.1, .7], [.3, .9]]
    return dict(text_effect=mean(y[1])-mean(y[0]),
                audio_effect=mean(b-a for a, b in y),
                interaction=(y[1][1]-y[1][0])-(y[0][1]-y[0][0]))


def geminilive():
    """用虛構打斷時刻、舊聲音停止和新回答首包的事件記錄，分開計算兩種時間。"""
    log_ms = [(1020, 1110, 1490), (2200, 2320, 2760)]
    return dict(stop_ms=[b-a for a, b, _ in log_ms],
                reply_ms=[c-a for a, _, c in log_ms])


def geminiomni():
    """對虛構的畫面與音軌事件，漏掉的音效另計，避免把缺值當作完美同步。"""
    pairs = [(1000, 1040), (2100, 2080), (3300, None)]
    delays = [b-a for a, b in pairs if b is not None]
    return dict(missing=len(pairs)-len(delays), signed_ms=mean(delays), mae_ms=mean(map(abs, delays)))


def nanobanana3():
    """在四格圖像編輯題中分開統計目標修改與背景漂移，避免未修改的輸入因全圖相似而勝出。"""
    x = [0, 0, 0, 0]
    def evaluate(y):
        return dict(edit_error=abs(y[0]-1), drift=mean(abs(a-b) for a, b in zip(x[1:], y[1:])))
    return dict(unchanged=evaluate(x), edited=evaluate([1, .2, .1, 0]))


def cases():
    import csv
    from pathlib import Path
    with Path(__file__).with_name("catalog.tsv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def rounded(value):
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    if isinstance(value, list):
        return [rounded(v) for v in value]
    return round(value, 6) if isinstance(value, float) else value


# Limit selectable callables to the registered, zero-argument probes.
PROBES = {fn.__name__: fn for fn in (
    vilbert, uniter, oscar, clip, dalle, ldm, avhubert, blip, flamingo, whisper,
    clap, blip2, siglip, biomedclip, imagebind, llava15, videollava, gemini15,
    merl, sd3, internvideo2, gpt4o, chameleon, openvla, colpali, neurolm,
    qwen2vl, pixtral, pi0, internvl25, januspro, qwen25omni, bagel, brainomni,
    qwen3omni, qwen3vl, medgemma15, kimi25, gemma4e2b, gemma4unified, leaf,
    qwen4, wemmomni, brainomni2, opus56, astra, geminilive, geminiomni, nanobanana3
)}


def report(case):
    fn = PROBES[case]
    return {"id": case, "synthetic": True, "probe": fn.__doc__, "result": rounded(fn())}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("case", nargs="?", choices=[*PROBES, "all"], default="all")
    p.add_argument("--list", action="store_true")
    args = p.parse_args()
    if args.list:
        for row in cases():
            print(row["id"], row["name"], sep="\t")
    else:
        for key in PROBES if args.case == "all" else [args.case]:
            print(json.dumps(report(key), ensure_ascii=False, allow_nan=False))
