"""Generate editable, self-contained SVG training and representation maps."""
from html import escape
from math import sin, exp

NAVY = "#112742"
INK = "#253e57"
GREEN = "#007467"
MINT = "#daf3eb"
TINT = "#e8eef6"
RUST = "#a74716"
GOLD = "#fbb555"
BG = "#f6f8f7"
WHITE = "#ffffff"

TRACK = dict(features="REPRESENTATION", forecast="FORECASTING", multi="MULTIVARIATE",
             eeg="EEG", ecg="ECG", bio="BIOSIGNALS")
NOTES = {
    "ar": ("Block rollout", "Append a prediction and read again"),
    "patch": ("Time patches", "Map a local window to one token"),
    "mask": ("Hidden regions", "Visible neighbors inform a missing span"),
    "quant": ("Quantile readout", "The band can widen with the horizon"),
    "moe": ("Expert routing", "Activate a subset for each token"),
    "flow": ("Flow matching", "Integrate a velocity field from noise"),
    "state": ("Recurrent memory", "Each update carries a state forward"),
    "axes": ("Sensor or variable × time", "Keep track of both axes"),
    "table": ("Rows in context", "Only earlier rows supply targets"),
    "vq": ("Discrete vocabulary", "Map local features to code indices"),
    "teacher": ("Latent supervision", "Match a representation in feature space"),
    "query": ("Pooling by attention", "A query reads weighted input features"),
    "pair": ("Contrastive views", "Pull paired representations together"),
    "label": ("Multi-label readout", "Independent scores can both be high"),
}


def diagram(r, number):
    group, route = r["group"], r["route"]
    motif, summary = NOTES[route]
    v = ['<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1020" viewBox="0 0 1400 1020" role="img">',
         f'<title>{escape(r["name"])} · {motif}</title>',
         '<desc>Read from the bottom. Training and representation overview. ' +
         escape(" / ".join(r[k] for k in ("input", "segments", "trunk", "target", "output", "side"))) + '</desc>',
         '<defs><marker id="arr" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="11" refY="6" orient="auto"><path d="M0 0 L12 6 L0 12Z" fill="#253e57"/></marker></defs>']
    put = v.append

    def box(x, y, w, h, color, edge="none", rx=16):
        put(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}" stroke="{edge}" stroke-width="2"/>')

    def label(x, y, s, fs=25, color=INK, weight=600, anchor="start"):
        put(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial, Liberation Sans, sans-serif" '
            f'font-size="{fs}" font-weight="{weight}" fill="{color}">{escape(str(s))}</text>')

    def line(points, color=INK, width=3, arrow=False, dashed=False):
        tail = ' marker-end="url(#arr)"' if arrow else ''
        tail += ' stroke-dasharray="7 7"' if dashed else ''
        put(f'<path d="M{" L".join(str(x)+" "+str(y) for x, y in points)}" stroke="{color}" '
            f'fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="{width}"{tail}/>')

    def dot(x, y, color, radius=10):
        put(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>')

    def link(x, y, x2, y2):
        line([(x, y), (x2, y2)], arrow=True)

    box(0, 0, 1400, 1020, BG, rx=0)
    box(0, 0, 1400, 164, NAVY, rx=0)
    label(56, 49, f'TIME SERIES     /     {number:02d}      +      {TRACK[group]}', 23, "#84ddd0", 700)
    label(52, 125, r["name"], 63, WHITE, 700)
    label(1340, 112, r["year"], 46, GOLD, 700, "end")
    box(52, 203, 674, 730, WHITE, "#cedbe1", 25)
    label(85, 253, "01     /     MODEL PATH", 23, GREEN, 700)
    label(686, 253, "READ UP", 21, INK, 600, "end")
    for i, (k, caption) in enumerate([("input", "INPUT"), ("segments", "UNITS"), ("trunk", "CORE"),
                                       ("target", "OBJECTIVE  /  READOUT"), ("output", "USE  /  OUTPUT")]):
        y = 797-127*i
        bg, edge, fg, tag = [(TINT, "#c8d6e5", INK, INK), (MINT, "#b0d9cd", NAVY, GREEN),
                             (GREEN, GREEN, WHITE, "#baf5e7"), ("#fff2dd", "#f5c789", NAVY, RUST),
                             (TINT, "#c8d6e5", INK, INK)][i]
        box(94, y, 586, 92, bg, edge)
        label(118, y+30, caption, 18, tag, 700)
        label(117, y+70, r[k], 30 if len(r[k]) > 24 else 32, fg, 700)
        if i < 4:
            link(388, y-1, 388, y-33)
    if route == "ar":
        line([(681, 335), (703, 335), (703, 843), (682, 843)], RUST, 3, True, True)
    box(768, 203, 580, 443, WHITE, "#cedbe1", 25)
    label(804, 253, "02     /     MECHANISM", 23, GREEN, 700)
    label(803, 312, motif, 34, NAVY, 700)
    box(805, 342, 505, 143, BG, rx=13)
    if route in ("patch", "mask", "ar", "vq"):
        for i in range(12):
            x = 835+i*38
            hidden = route == "mask" and i in (4, 5, 6, 9)
            color = GOLD if hidden or (route == "ar" and i >= 8) else GREEN
            h = 36+int(19*sin(i*1.24))
            box(x, 415-h, 26, h, color, rx=4)
        for j in range(3):
            text = {"vq": ["ID 3", "ID 1", "ID 3"], "ar": ["past", "past", "next"],
                    "patch": ["token 1", "token 2", "token 3"], "mask": ["given", "masked", "partial"]}[route][j]
            box(835+152*j, 428, 140, 40, MINT if text not in ("next", "masked") else "#ffe2b5", rx=7)
            label(905+152*j, 455, text, 21, INK, 600, "middle")
    elif route in ("axes", "table"):
        for i in range(4):
            for j in range(9):
                color = TINT
                if route == "axes":
                    color = GOLD if j == 4 else GREEN if i == 1 else TINT
                elif j == 8:
                    color = GOLD if i > 1 else GREEN
                box(841+j*49, 359+i*28, 41, 21, color, rx=4)
    elif route == "quant":
        line([(834, 421), (887, 395), (931, 427), (976, 405)], GREEN, 5)
        for i in (-1, 0, 1):
            line([(976, 405), (1060, 423+17*i), (1150, 389+29*i), (1268, 416+47*i)],
                 GREEN if i == 0 else RUST, 4, dashed=bool(i))
    elif route in ("moe", "query"):
        for i in range(5):
            x = 860+i*98
            use = route == "query" or i in (1, 3)
            if use:
                if route == "query":
                    link(x, 377, 1056+(i-2)*10, 437)
                else:
                    link(1056, 437, x, 383)
            box(x-23, 353, 46, 27, GREEN if use else "#c5d6df", rx=6)
        box(990, 439, 132, 37, GOLD, rx=8)
        label(1056, 465, "query" if route == "query" else "router", 22, NAVY, 700, "middle")
    elif route in ("pair", "teacher"):
        for i, text in enumerate(["view A", "view B"] if route == "pair" else ["student", "target"]):
            x = 834+i*293
            box(x, 383, 152, 62, MINT if i == 0 else "#ffe5bc", rx=9)
            label(x+76, 422, text, 24, INK, 700, "middle")
        link(998, 413, 1046, 413)
        link(1116, 413, 1068, 413)
    elif route == "label":
        for i, p in enumerate((.92, .80, .23)):
            box(849, 360+i*39, 386, 24, TINT, rx=5)
            box(849, 360+i*39, int(386*p), 24, GREEN if p > .5 else GOLD, rx=5)
            label(1282, 380+i*39, f"{p:.2f}", 20, INK, 700, "end")
    elif route == "flow":
        for i in range(4):
            line([(840, 367+i*31), (960, 395+i*13), (1110, 421-i*11), (1260, 459-i*30)],
                 [RUST, GREEN, INK, GREEN][i], 3, True)
    elif route == "state":
        for i in range(4):
            x = 865+127*i
            if i:
                link(x-97, 413, x-32, 413)
            dot(x, 413, GREEN, 29)
            label(x, 421, f"h{i}", 21, WHITE, 700, "middle")
    else:
        raise KeyError(route)
    label(805, 534, summary, 23, INK)
    label(805, 598, r["side"], 30, RUST, 700)
    box(768, 674, 580, 259, NAVY, rx=25)
    label(804, 723, "03     /     ILLUSTRATIVE SIGNAL", 22, "#a3dece", 700)
    for y in (765, 808, 851):
        line([(804, y), (1311, y)], "#344e65", 1)
    def sample(i, j):
        if group == "ecg":
            t = i % 63 - 26
            return 43*exp(-(t/1.9)**2)-16*exp(-((t-3)/2)**2)+10*exp(-((t-15)/5)**2)
        if group == "eeg":
            return 7*sin(.39*i+j)+4*sin(1.3*i+2*j)+6*sin(.08*i+j)*cosine_phase(i, j)
        return 20*sin(i*.088)+7*sin(.35*i)+13*sin(.03*i+1)+.05*(i-85)
    def cosine_phase(i, j):
        return sin(i*.42+j*1.82)
    for j in range(3 if group == "eeg" else 1):
        base = (769+j*42) if group == "eeg" else 812
        line([(804+i*3, base-round(sample(i, j))) for i in range(170)], ["#76e3cc", GOLD, WHITE][j], 3)
    label(805, 901, "time", 20, WHITE)
    line([(862, 894), (1304, 894), (1294, 888)], WHITE, 2)
    label(54, 984, "ARCHITECTURE ATLAS      /      Training and use overview", 21, INK)
    label(1345, 984, "Concept sketch   ·   not to scale", 21, INK, 500, "end")
    return "\n".join(v+["</svg>", ""])
