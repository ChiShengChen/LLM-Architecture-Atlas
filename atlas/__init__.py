"""Model data and shared utilities. No downloads or API calls on import."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = {m["id"]: m for m in json.loads((ROOT / "data/models.json").read_text("utf-8"))}
VISION = set("glm-54 llava-15 gemma-3 gemma-4 gemma-4-moe llama-4 qwen-3-vl qwen-35 qwen-36 qwen-38 qwen-4 kimi-k25 kimi-k3 kimi-k31 deepseek-v41 minimax-m3 minimax-m31 muse-spark-open mistral-large-3 mistral-large-4 mistral-5-nano mistral-5-flash".split())
LABELS = dict(spec="原始設定或模型卡", paper="論文或局部披露", mirror="原廠資料＋轉換設定", interface="公開介面／訓練流程")
def structural(m):
    return m["status"] != "interface"

def size(x):
    return f"{x:,}" if x is not None else "—"

def depth(m):
    c = m["config"]
    if m["kind"] == "seq":
        return "{0} + {0}".format(c["layers"])
    if m["kind"] == "subloop":
        return f"{c['prefix']} + {c['repeated']} × {c['passes']} + {c['suffix']}"
    if "passes" in c:
        return f"{c['layers']} × {c['passes']}"
    return size(c.get("layers"))

def routed(m):
    c = m["config"]
    if not c.get("experts"):
        return "—"
    return f"{c['top']} / {c['experts']}" + (f" + {c['shared']}" if c.get('shared') else "")

def heads(m):
    c = m["config"]
    if "q" not in c:
        return "—"
    return str(c["q"]) + (" / " + str(c["kv"]) if "kv" in c else " Q")

def kv_bytes(c, tokens, batch=1, element=2):
    """One regular K/V attention invocation, no quantization metadata or padding."""
    if min(tokens, batch, element) < 1:
        raise ValueError("Positive sizes required")
    return 2 * batch * tokens * c["kv"] * c["head"] * element
