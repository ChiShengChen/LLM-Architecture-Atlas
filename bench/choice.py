"""Stratified MMLU-Pro slice. Zero-shot next-letter likelihood, no generated solutions."""
from collections import Counter
import random

import numpy as np
import pyarrow.parquet as pq
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from .core import DATA, checkpoint, save, ci


def sample(rows):
    rng = random.Random(2026)
    groups = sorted({r["category"] for r in rows})
    assert len(groups) == 14
    return [item for key in groups for item in rng.sample([r for r in rows if r["category"] == key], 20)]


def prompt(r, shift):
    options = r["options"]
    n = len(options)
    values = options[shift:] + options[:shift]
    assert 2 <= n <= 10 and r["answer_index"] in range(n)
    question = "Question: "+r["question"]+"\n"
    choices = "".join(f"{chr(65+i)}. {v}\n" for i, v in enumerate(values))
    return question+choices+"Answer:", (r["answer_index"]-shift) % n


@torch.inference_mode()
def main():
    rows = pq.read_table(DATA/"mmlu-test.parquet",
                         columns=["category", "question", "answer_index", "options"]).to_pylist()
    items = sample(rows)
    counts = np.array([len(r["options"]) for r in items])
    result = {}
    for size in ("14m", "31m"):
        path = checkpoint("EleutherAI/pythia-"+size)
        m = AutoModelForCausalLM.from_pretrained(path, local_files_only=True, use_safetensors=True,
                                               torch_dtype=torch.float32).eval()
        tok = AutoTokenizer.from_pretrained(path, local_files_only=True)
        ids = [tok.encode(" "+chr(65+i), add_special_tokens=False) for i in range(10)]
        assert all(len(t) == 1 for t in ids)
        vocab = torch.tensor(ids).flatten()
        scores = []
        guess = []
        for shift in [0, 1]:
            ordered = [prompt(r, shift) for r in items]
            questions = [tok.encode(q, add_special_tokens=False) for q, _ in ordered]
            assert max(map(len, questions)) <= m.config.max_position_embeddings
            target = np.array([y for _, y in ordered])
            pred = np.empty(len(items), dtype=int)
            order = np.argsort(list(map(len, questions)), kind="stable")
            for start in range(0, len(items), 8):
                ix = order[start:start+8]
                x = torch.nn.utils.rnn.pad_sequence([torch.tensor(questions[i]) for i in ix],
                                                   batch_first=True, padding_value=0)
                mask = torch.arange(x.shape[1])[None, :] < torch.tensor([len(questions[i]) for i in ix])[:, None]
                # Right padding is causal and cannot affect earlier positions.
                last = m.gpt_neox(x, attention_mask=mask.long(), use_cache=False).last_hidden_state
                z = last[torch.arange(len(ix)), mask.sum(1)-1]
                logits = z @ m.get_output_embeddings().weight[vocab].T
                logits[torch.arange(10)[None, :] >= torch.tensor(counts[ix])[:, None]] = -torch.inf
                pred[ix] = logits.argmax(1).numpy()
            scores.append((pred == target).astype(float))
            guess.append(pred)
        a, b = scores
        result[size] = dict(accuracy=a.mean(), rotated_accuracy=b.mean(),
                            original_minus_rotated=ci(a-b),
                            same_content=(guess[0] == ((guess[1]+1) % counts)).mean(),
                            same_letter=(guess[0] == guess[1]).mean(),
                            first_choice_share=(guess[0] == 0).mean(),
                            letter_counts=np.bincount(guess[0], minlength=10).tolist(),
                            hits_by_subject={k:int(a[[r["category"] == k for r in items]].sum())
                                             for k in sorted({r["category"] for r in items})})
        print(size, a.mean(), b.mean(), result[size]["same_content"], flush=True)
    save("choice", dict(seed=2026, n=len(items), choices=dict(Counter(counts.tolist())),
                        uniform=np.mean(1/counts), models=result))


if __name__ == "__main__":
    main()
