"""Generate portable SVG diagrams. All geometry and examples are original."""
from html import escape

NAVY = "#10233e"
TEAL = "#006855"
BERRY = "#844123"
GREEN = "#ccefe2"
ORANGE = "#ffe6cc"
WHITE = "#ffffff"
GREY = "#486075"

NOTES = {
    "score": ("Dual encoders", "Shared space", "Compare vectors", "The two inputs can be encoded", "independently before scoring."),
    "late": ("Late interaction", "MaxSim", "Sum row maxima", "A query term may match a", "different patch in each row."),
    "joint": ("Joint representation", "Input mixing", "Combine streams", "Source and task determine", "which tokens can interact."),
    "cross": ("Cross-attention", "Read from memory", "Query + keys + values", "The query length sets the", "number of output positions."),
    "query": ("Query bottleneck", "Fixed-size readout", "Fixed output slots", "More input still increases", "the cost of reading memory."),
    "prefix": ("Visual projection", "Project and join", "Media inside context", "After projection, each media", "position uses model context."),
    "flow": ("Iterative generation", "Repeated updates", "Refine a latent state", "Conditioning is reused across", "multiple sampling steps."),
    "split": ("Separate visual paths", "Two representations", "Read and generate", "Visual understanding and", "synthesis use distinct inputs."),
    "omni": ("Streaming generation", "Text and speech", "Speech follows state", "Measure first text and first", "audio separately."),
    "api": ("Public interface", "Observable only", "Inputs and outputs", "The dashed region hides", "undisclosed internals."),
}
SPECIAL = {
    "internvideo2": ("Training stages", "Video pretraining", "Progressive objectives", "The arrows summarize training", "stages, not a single forward pass."),
    "brainomni": ("Sensor encoding", "Sensor metadata", "Signals and positions", "Match sensor metadata to", "the corresponding channels."),
    "avhubert": ("Synchronous streams", "Time alignment", "Audio and lip frames", "Both streams must describe", "the same time interval."),
    "dalle": ("Autoregressive training", "Causal ordering", "Predict visual IDs", "Image codes are targets in", "the training sequence."),
    "januspro": ("Separate visual paths", "Two representations", "Select by task", "Select a branch by task.", "Both use the same backbone."),
    "flamingo": ("Gated attention", "Visual memory", "Read via a gate", "Resample visual inputs only.", "Text stays on the LM path."),
    "qwen3vl": ("Visual projection", "DeepStack", "Add at early layers", "Feature indexes 8, 16, 24", "supply extra visual signals."),
    "qwen4": ("Visual projection", "Visual merger", "No DeepStack taps", "This checkpoint has an empty", "intermediate feature list."),
    "qwen3omni": ("Streaming generation", "Speech branch", "Causal audio output", "Speech synthesis reads prior", "codes, never future codes."),
    "siglip": ("Dual encoders", "Sigmoid objective", "Score independent pairs", "Each loss term has its own", "positive or negative label."),
    "chameleon": ("Early fusion", "Causal ordering", "Interleaved tokens", "One stream can condition", "on earlier mixed tokens."),
}


def diagram(row, number):
    sid, style = row["id"], row["style"]
    family, caption, detail, l1, l2 = SPECIAL.get(sid, NOTES[style])
    api = style == "api"
    v = ['<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1020" viewBox="0 0 1400 1020" role="img">',
         f'<title>{escape(row["name"])} · {escape(family)}</title>',
         '<desc>Read upwards. '+escape(" / ".join(row[k] for k in ("input_a", "input_b", "fusion", "core", "output")))+'</desc>',
         '<defs><marker id="a" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="11" refY="6" orient="auto"><path d="M0 0 L12 6 L0 12Z" fill="#223b54"/></marker></defs>']
    def box(x, y, w, h, fill, stroke="none", r=16, dash=False):
        extra = ' stroke-dasharray="9 8"' if dash else ""
        v.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"{extra}/>')
    def txt(x, y, t, size=26, c=NAVY, weight=600, anchor="middle", width=None):
        if width:
            # Conservative width estimate including non-monospaced glyphs.
            est = sum(.33 if ch in " .lij·I/" else .88 if ch in "mwWM" else .65 for ch in t)
            size = min(size, int(width / est))
        v.append(f'<text x="{x}" y="{y+round(size*.33)}" text-anchor="{anchor}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}">{escape(t)}</text>')
    def route(coords, end=True, stroke="#223b54", dashed=False):
        d = "M"+" L".join(f"{x} {y}" for x, y in coords)
        extra = (' marker-end="url(#a)"' if end else '') + (' stroke-dasharray="6 9"' if dashed else '')
        v.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"{extra}/>')
    def node(x, y, w, t, color=WHITE, stroke=GREY, ink=NAVY, h=78, fs=26, dash=False):
        box(x-w//2, y-h//2, w, h, color, stroke, 15, dash)
        txt(x, y, t, fs, ink, 650, width=w-32)
    box(0, 0, 1400, 1020, "#f7f8f6", r=0)
    box(0, 0, 1400, 166, NAVY, r=0)
    txt(58, 43, f'MULTIMODAL   /   {number:02d}      +      {row["year"]}', 21, "#73ecce", 700, "start")
    txt(55, 108, row["name"], 54, WHITE, 700, "start", 915)
    txt(1341, 105, family, 26, "#edf5fc", 500, "end", 374)
    box(48, 212, 848, 722, "#e9eff2", "#cfdbde", 36)
    box(84, 349, 776, 315, "#d8e5ec" if api else "#d4ebde", "#9ab6ae", 27, api)
    x0, x1, mid = 277, 667, 472
    # Model-specific routing. A prefix connector transforms A only.
    one_side = style == "prefix" or sid == "flamingo"
    node(mid, 276, 600, row["output"], NAVY, NAVY, WHITE, 84, 30)
    route([(mid, 404), (mid, 320)])
    node(mid, 443, 608, row["core"], WHITE, GREY if api else TEAL, NAVY, 78, 29, api)
    for x, k, fill, dark in [(x0, "a", GREEN, TEAL), (x1, "b", ORANGE, BERRY)]:
        node(x, 863, 365, row["input_"+k], fill, dark, dark, 75, 25)
        route([(x, 824), (x, 775)])
        node(x, 734, 365, row["encoder_"+k], WHITE, dark, dark, 78, 25)
    if one_side:
        node(333, 583, 438, row["fusion"], WHITE, TEAL, NAVY, fs=24)
        route([(x0, 694), (x0, 625)])
        route([(333, 543), (333, 484)])
        route([(x1, 694), (x1, 484)])
        txt(688, 586, "text", 19, BERRY, 600, "start")
    else:
        node(mid, 583, 608, row["fusion"], WHITE, GREY if api else TEAL, NAVY, fs=27, dash=api)
        for x in [x0, x1]:
            route([(x, 694), (x, 624)])
        route([(mid, 543), (mid, 484)])
    if style == "flow":
        route([(778, 441), (827, 441), (827, 581), (780, 581)], True, TEAL)
    if sid == "vilbert":
        route([(178, 441), (118, 441), (118, 581), (165, 581)], True, TEAL)
    if sid == "qwen3vl":
        route([(93, 731), (70, 731), (70, 441), (165, 441)], True, TEAL, True)
    # A keyed, deliberately unscaled schematic for the corresponding operation.
    box(943, 212, 411, 722, WHITE, "#d2dfe6", 29)
    txt(978, 265, "MECHANISM", 19, TEAL, 700, "start")
    txt(978, 320, caption, 31, NAVY, 700, "start", 347)
    route([(975, 366), (1319, 366)], False, "#dce4e9")
    cx = 1148
    def strip(n, y, color, span=282, h=43, split=0):
        dx = span/n
        for i in range(n):
            box(round(cx-span/2+dx*i), y, round(dx)-6, h, ORANGE if split and i>=split else color, BERRY if split and i>=split else TEAL, 6)
    if style in ("score", "late", "cross"):
        for j in range(3):
            box(991, 448+67*j, 29, 45, ORANGE, BERRY, 6)
            for i in range(5):
                x = 1039+i*57
                if j == 0:
                    box(x, 401, 45, 26, GREEN, TEAL, 6)
                hi = i == (2*j+1)%5
                box(x, 448+67*j, 45, 45, TEAL if hi else ["#e4f1f1", "#c5e0db", "#a3cec7"][(i*2+j)%3], r=6)
        txt(cx, 677, "terms × patches" if style == "late" else "pairwise scores", 22, GREY, 500)
    elif style == "query":
        strip(9, 619, GREEN)
        for i in range(9):
            for j in range(3):
                route([(1020+i*31, 615), (1051+j*94, 462)], False, "#bfd3d1")
        strip(3, 414, GREEN)
        txt(cx, 695, "queries read memory", 21, GREY, 500)
    elif style == "flow":
        node(cx, 460, 226, "state at t", GREEN, TEAL, fs=22)
        node(cx, 619, 226, "model step", ORANGE, BERRY, fs=22)
        route([(cx, 579), (cx, 501)])
        route([(1264, 460), (1294, 460), (1294, 619), (1264, 619)])
    elif api:
        node(cx, 451, 273, "response", GREEN, TEAL, fs=22)
        node(cx, 637, 273, "request", ORANGE, BERRY, fs=22)
        route([(cx, 595), (cx, 493)], True, GREY, True)
        txt(cx+43, 546, "?", 32, GREY)
    elif style == "omni":
        node(cx, 630, 295, "hidden states", GREEN, TEAL, fs=23)
        for i, s in enumerate(["text", "audio"]):
            x = 1065+i*166
            node(x, 454, 142, s, ORANGE, BERRY, fs=23)
            route([(x, 589), (x, 496)])
    elif style == "split":
        node(cx, 462, 310, "shared backbone", GREEN, TEAL, fs=23)
        for i, s in enumerate(["semantic", "visual"]):
            x = 1065+i*166
            node(x, 633, 151, s, ORANGE, BERRY, fs=22)
            route([(x, 592), (x, 503)])
    else:
        strip(7, 423, GREEN, split=4)
        strip(4, 614, GREEN, 164)
        route([(cx, 612), (cx, 471)])
        txt(cx, 696, "schematic positions", 21, GREY, 500)
    txt(cx, 756, detail, 24, TEAL, 700, width=360)
    txt(cx, 819, l1, 22, GREY, 450, width=359)
    txt(cx, 855, l2, 22, GREY, 450, width=359)
    txt(57, 974, "READ UPWARDS     /     INPUTS TO OUTPUTS", 19, GREY, 600, "start")
    txt(1341, 974, "PUBLIC I/O ONLY" if api else "CONCEPTUAL VIEW     /     NOT TO SCALE", 19, GREY, 600, "end")
    return "\n".join(v+["</svg>", ""])
