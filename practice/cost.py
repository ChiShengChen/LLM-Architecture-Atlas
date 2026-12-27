"""Inference estimates for decoder checkpoints with explicitly supported KV layouts."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Approximate nominal billions. Only these KV layouts are implemented.
SIZES = {"gpt-2":.124, "phi-3":3.8, "phi-4":14, "llama-3":8, "llama-31":8,
         "qwen-2":7.62, "qwen-3":8.2, "mistral":7.3, "mixtral":46.7,
         "nanbeige-42":3, "deepseek-v3":671}


def presets():
    with (ROOT / "data/comparison.csv").open(encoding="utf8") as f:
        for r in csv.DictReader(f):
            k = r["id"]
            if k not in SIZES:
                continue
            c = {a: int(r[a] or 0) for a in
                 ("layers","width","q","kv","head","ff","vocab","limit","passes",
                  "latent","mla_rope","experts","top")}
            c.update(name=r["name"], id=k, params=SIZES[k], active={
                     "mixtral":12.9, "deepseek-v3":37}.get(k, SIZES[k]),
                     window=4096 if k=="mistral" else 0, gated=k!="gpt-2")
            yield c


def estimate(c, context=4096, batch=1, weight_bits=16, kv_bits=16,
             memory_gib=24, reserve_gib=2, generated=0):
    """Estimated tensor bytes. context = prompt length. generated also occupies KV."""
    if not all(type(n) is int for n in (context, batch, generated, weight_bits, kv_bits)):
        raise ValueError("Integers required for bits, counts and lengths")
    if context < 1 or batch < 1 or generated < 0 or context+generated > c["limit"]:
        raise ValueError("Invalid batch or model length")
    if weight_bits not in (4,8,16,32) or kv_bits not in (8,16,32):
        raise ValueError("Unsupported element size")
    if not (0 <= reserve_gib < memory_gib < 1e6):
        raise ValueError("Memory must exceed nonnegative reserve")
    h = c["layers"] * (c["passes"] or 1)
    t = context + generated
    kept = min(c["window"] or t, t)
    kv = (c["latent"] + c["mla_rope"]) if c["latent"] else 2*c["kv"]*c["head"]
    if not kv:
        raise ValueError("Missing KV geometry")
    w_bytes = round(c["params"] * 1e9 * weight_bits / 8)
    seq_bytes = h * kept * kv * kv_bits // 8
    free = (memory_gib-reserve_gib) * 2**30 - w_bytes
    # A single [B,T,d] hidden state in FP16. Do not sum into the reserved budget.
    state = 2 * batch * context * c["width"]
    out = dict(weights_bytes=w_bytes, kv_bytes=batch*seq_bytes, calls=h, stored=kept,
               kv_per_token_bytes=h*kv*kv_bits//8, hidden_fp16_bytes=state,
               ideal_batch_cap=max(0, int(free // seq_bytes)),
               total_gib=(w_bytes + batch*seq_bytes) / 2**30,
               reserved_margin_gib=(free-batch*seq_bytes)/2**30,
               prefill_macs=None, decode_macs=None)
    if not c["latent"]:
        d, q, k = c["width"], c["q"]*c["head"], c["kv"]*c["head"]
        dense = 2*d*(q+k) + (3 if c["gated"] else 2)*d*c["ff"]*(c["top"] or 1)
        dense += d*c["experts"]
        m = min(context, c["window"] or context)
        pairs = m*(m+1)//2 + m*(context-m)
        # Ideal triangular matmuls. Last position only goes to the LM head.
        out["prefill_macs"] = batch*(h*(context*dense + 2*q*pairs) + d*c["vocab"])
        out["decode_macs"] = batch*(h*(dense + 2*q*kept) + d*c["vocab"])
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = {p["id"]:p for p in presets()}
    parser.add_argument("id", choices=options)
    for key, default in dict(context=4096,batch=1,weight_bits=16,kv_bits=16,
                             memory_gib=24.,reserve_gib=2.,generated=0).items():
        parser.add_argument("--"+key.replace("_","-"), type=type(default), default=default)
    args = vars(parser.parse_args())
    c = options[args.pop("id")]
    try:
        print(json.dumps(estimate(c, **args), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
