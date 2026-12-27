"""Conditional continuation NLL and controlled context permutation on WikiText-2."""
import math
import numpy as np
import torch
import torch.nn.functional as F
from .core import DATA, checkpoint, timing, save, ci


@torch.inference_mode()
def main():
    from transformers import AutoTokenizer, AutoModelForCausalLM
    import pyarrow.parquet as pq
    content = "\n".join(pq.read_table(DATA/"wiki.parquet", columns=["text"])["text"].to_pylist())
    tokenizer = AutoTokenizer.from_pretrained(checkpoint("EleutherAI/pythia-14m"), local_files_only=True)
    ids = tokenizer(content, add_special_tokens=False, verbose=False)["input_ids"]
    starts = np.linspace(0, len(ids) - 320, 64, dtype=int)
    assert min(np.diff(starts)) >= 320
    windows = torch.tensor([ids[i:i+320] for i in starts])
    result = {}
    for size in ("14m", "31m"):
        path = checkpoint("EleutherAI/pythia-"+size)
        assert AutoTokenizer.from_pretrained(path, local_files_only=True)(
            content, add_special_tokens=False, verbose=False)["input_ids"] == ids
        model = AutoModelForCausalLM.from_pretrained(path, torch_dtype=torch.float32,
                    local_files_only=True, use_safetensors=True).eval()
        def score(prefix):
            inputs = torch.cat([prefix, windows[:, 256:]], dim=1)
            losses = []
            for x in inputs.split(4):
                logits = model(x[:, :-1], use_cache=False, logits_to_keep=64).logits
                loss = F.cross_entropy(logits.transpose(1, 2), x[:, -64:], reduction="none")
                losses.extend(loss.mean(1).tolist())
            return np.array(losses)
        nll = {"ctx32": score(windows[:, 224:256]), "ctx256": score(windows[:, :256]),
               "swapped256": score(windows[:, :256].roll(1, 0))}
        latencies = {}
        for n in (32, 256):
            x = windows[:1, 256-n:256]
            def first():
                return model(x, use_cache=True, logits_to_keep=1)
            a = timing(first)
            import time
            durations = []
            for _ in range(21):
                y = first()
                token = y.logits[:, -1:].argmax(-1)
                t = time.perf_counter_ns()
                for i in range(16):
                    y = model(token, past_key_values=y.past_key_values, use_cache=True)
                    token = y.logits[:, -1:].argmax(-1)
                durations.append((time.perf_counter_ns() - t)/16e6)
            latencies[n] = dict(prefill=a, decode_ms_per_token_p50=np.median(durations[1:]),
                                decode_ms_per_token_p95=np.quantile(durations[1:], .95))
        result[size] = dict(params=sum(p.numel() for p in model.parameters()), batch1=latencies,
             ppl={k: math.exp(v.mean()) for k, v in nll.items()},
             mean_nll_by_block={k:v.tolist() for k,v in nll.items()},
             short_minus_long=ci(nll["ctx32"]-nll["ctx256"]),
             swapped_minus_long=ci(nll["swapped256"]-nll["ctx256"]))
        print(size, result[size]["ppl"], flush=True)
    save("language", dict(models=result, block_starts=starts.tolist(), tokens_scored=4096,
                          token_count=len(ids)))


if __name__ == "__main__":
    main()
