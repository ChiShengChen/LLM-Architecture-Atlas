"""Two-branch LCMv1 computation, using the config and the measured CPU shapes."""
from html import escape


def diagram():
    ink, green, orange, grey = "#112742", "#006e60", "#a94818", "#415d73"
    mint, sand, blue = "#daf3eb", "#ffedcf", "#e5edf8"
    v = ['<svg xmlns="http://www.w3.org/2000/svg" width="1480" height="1450" viewBox="0 0 1480 1450" role="img">',
         '<title>Large Cognition Model · LCMv1 training and transfer</title>',
         '<desc>Bottom up. A shared channel map and patch embedding feed a masked student and a full teacher. '
         'All normalized representations are aligned, but only hidden patches contribute to reconstruction.</desc>']
    for key, col in (("g", green), ("o", orange), ("b", ink)):
        v.append(f'<defs><marker id="{key}" markerUnits="userSpaceOnUse" markerWidth="15" '
                 f'markerHeight="14" refX="11" refY="6" orient="auto"><path d="M0 0 L12 6 L0 12Z" fill="{col}"/></marker></defs>')

    def label(x, y, t, fs=25, color=ink, bold=600, anchor="middle"):
        v.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{bold}" '
                 f'font-family="Arial, Liberation Sans, sans-serif" fill="{color}">{escape(t)}</text>')

    def rect(x, y, w, h, bg, edge="none", r=19):
        v.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{bg}" stroke="{edge}" stroke-width="2"/>')

    def unit(cx, y, width, title, detail, bg=mint, edge=green):
        rect(cx-width//2, y, width, 94, bg, edge)
        label(cx, y+38, title, 28, edge, 700)
        label(cx, y+72, detail, 22, ink, 400)

    def path(d, color="b", dash=False):
        dashed = ' stroke-dasharray="9 7"' if dash else ''
        c = {"b": ink, "g": green, "o": orange}[color]
        v.append(f'<path d="M{d}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" '
                 f'marker-end="url(#{color})"{dashed}/>')

    rect(0, 0, 1480, 1450, "#f6f8f7", r=0)
    rect(0, 0, 1480, 157, ink, r=0)
    label(56, 50, "EEG    /    ARCHITECTURE ATLAS     +     CHEN ET AL.", 23, "#9ee9d8", 600, "start")
    label(53, 117, "Large Cognition Model", 60, "#ffffff", 700, "start")
    label(1422, 66, "LCMv1  /  REIMPLEMENTATION", 27, "#ffc078", 700, "end")
    label(1422, 114, "Public code  ·  ed9f15b", 24, "#ffffff", 400, "end")
    rect(36, 192, 948, 1168, "#ffffff", "#cbd8df", 30)
    rect(1013, 192, 430, 1168, "#edf2f7", "#cbd8df", 30)
    label(75, 248, "01    /    SELF-SUPERVISED TRAINING", 25, green, 700, "start")
    label(948, 248, "READ UP", 20, grey, 700, "end")
    unit(511, 284, 516, "Total loss    LA  +  λ LR", "λ = 1.0 by default", sand, orange)
    unit(281, 442, 404, "Reconstruct  ·  LR", "MSE on 264 masked patches", sand, orange)
    unit(745, 442, 404, "Align  ·  LA", "MSE after LN on all 352 tokens", sand, orange)
    path("281 441 V381", "o")
    path("745 441 V381", "o")
    unit(281, 600, 404, "Reconstruction head", "512 → 512 → 64   /   GELU")
    path("281 599 V539")
    label(745, 629, "Stop gradient", 24, grey)
    label(745, 666, "Target features", 21, grey, 400)
    unit(281, 762, 404, "Student encoder", "Updated by gradient descent")
    unit(745, 762, 404, "Teacher encoder", "Updated by moving average", blue, ink)
    path("281 761 V697")
    path("387 760 V725 H512 V571 H615 V539", "g")
    path("874 761 V539")
    path("483 806 H540", "o", True)
    label(512, 884, "EMA  ·  0.996 → 1.0", 20, orange)
    unit(281, 919, 404, "75% masked", "264 replaced   /   88 visible")
    unit(745, 919, 404, "Full input", "352 visible   /   same trial", blue, ink)
    path("281 918 V859")
    path("745 918 V859")
    unit(511, 1075, 678, "22 channels × 16 patches = 352 tokens", "64 samples → 512 features   +   channel and time embeddings")
    path("281 1074 V1016")
    path("745 1074 V1016")
    unit(511, 1224, 678, "Linear map   ·   128 slots → 22 channels", "4 s × 256 Hz = 1,024 samples per input channel", blue, ink)
    path("511 1223 V1172")
    path("171 1271 H58 V485 H77", "o", True)
    label(111, 1178, "target", 19, orange)
    label(1228, 248, "02    /    EACH ENCODER", 24, green)
    unit(1228, 286, 374, "Final LayerNorm", "352 × 512 during pretraining", blue, ink)
    unit(1228, 435, 374, "10 pre-norm blocks", "8 heads   /   FFN width 2,048")
    path("1228 434 V383")
    unit(1228, 585, 374, "Residual Conv1d", "k = 7, 7, 1   /   256, 512, 512")
    path("1228 584 V532")
    label(1228, 720, "Input width 512", 22, grey, 400)
    path("1228 696 V682")
    rect(1045, 759, 362, 2, "#c6d3de", r=0)
    label(1228, 820, "03    /    CLASSIFICATION", 24, green)
    unit(1228, 859, 374, "Task logits", "LayerNorm + linear on CLS", sand, orange)
    unit(1228, 1012, 374, "Student encoder", "353 × 512 in this example")
    path("1228 1011 V956")
    unit(1228, 1165, 374, "Prepend CLS", "Unmasked patch embeddings", blue, ink)
    path("1228 1164 V1109")
    label(1228, 1313, "No teacher in the classifier", 23, grey, 400)
    label(55, 1414, "Tensors shown per example   ·   Shapes checked with synthetic inputs", 22, grey, 500, "start")
    label(1424, 1414, "2025 paper   /   public rebuild", 22, grey, 600, "end")
    return "\n".join(v+["</svg>", ""])
