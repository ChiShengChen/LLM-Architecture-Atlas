"""Small local inference check. No server, queue, disk IO or network in the timer."""
import time

import numpy as np
import torch
from transformers import AutoModelForCausalLM
from .core import checkpoint, save


def stats(values):
    return dict(p50=np.median(values), p95=np.quantile(values, .95))


@torch.inference_mode()
def main():
    torch.set_num_threads(1)
    rows = []
    for size in ("14m", "31m"):
        m = AutoModelForCausalLM.from_pretrained(checkpoint("EleutherAI/pythia-"+size),
                torch_dtype=torch.float32, local_files_only=True, use_safetensors=True).eval()
        p = sum(w.numel() for w in m.parameters())
        for length in (32, 256):
            tokens = torch.arange(1, length+1)[None, :]
            first_ms, total_ms, decode_ms = [], [], []
            for trial in range(23):
                t0 = time.perf_counter_ns()
                out = m(tokens, use_cache=True, logits_to_keep=1)
                token = out.logits[:, -1:].argmax(-1)
                t1 = time.perf_counter_ns()
                for _ in range(15):
                    out = m(token, use_cache=True, past_key_values=out.past_key_values, logits_to_keep=1)
                    token = out.logits[:, -1:].argmax(-1)
                t2 = time.perf_counter_ns()
                if trial >= 3:
                    first_ms.append((t1-t0) / 1e6)
                    total_ms.append((t2-t0) / 1e6)
                    decode_ms.append((t2-t1) / 15e6)
            # The 16th emitted token is not consumed by a subsequent forward pass.
            cache = out.past_key_values
            nbytes = sum(t.numel()*t.element_size() for pair in cache for t in pair)
            calc = 2*m.config.num_hidden_layers*m.config.hidden_size*(length+15)*4
            assert cache.get_seq_length() == length+15 and nbytes == calc
            rows.append(dict(model=size, params=p, input_tokens=length, outputs=16,
                             cache_bytes=nbytes, cache_formula_bytes=calc, weights_bytes=p*4,
                             ttft_ms=stats(first_ms), decode_ms_per_token=stats(decode_ms),
                             total_ms=stats(total_ms), tokens_per_second=16000/np.mean(total_ms)))
            print(size, length, round(float(rows[-1]["tokens_per_second"]), 2), nbytes, flush=True)
    save("serving", dict(warmup=3, trials=20, batch=1, inputs="integer ids from 1 to length", rows=rows))


if __name__ == "__main__":
    main()
