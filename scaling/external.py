"""Extract fields only from the published Pythia v1 zero-shot evaluations."""
import json
from bench.core import DATA, WORK
from .protocol import P_STEPS, SIZES, verify


def extract():
    verify()
    rows = []
    for size in SIZES:
        for step in P_STEPS:
            name = f"{size}_step{step}.json"
            record = json.loads((DATA/name).read_text())
            cfg = record["config"]
            args = dict(s.split('=', 1) for s in cfg["model_args"].split(','))
            task = "lambada_openai"
            if (cfg["model"] != "hf-causal" or cfg["num_fewshot"] != 0 or cfg["limit"] is not None or
                args["pretrained"] != "EleutherAI/pythia-v1.1-"+size or args["revision"] != f"step{step}"
                or record["versions"][task] != 0):
                raise ValueError(name)
            r = record["results"][task]
            rows.append(dict(file=name, size=size, step=step, ppl=r["ppl"], accuracy=r["acc"],
                             ppl_se=r["ppl_stderr"], accuracy_se=r["acc_stderr"]))
    return dict(origin="EleutherAI/pythia", task="lambada_openai", fewshot=0, rows=rows)


if __name__ == "__main__":
    WORK.mkdir(parents=True, exist_ok=True)
    out = extract()
    (WORK/"pythia.json").write_text(json.dumps(out, indent=2, allow_nan=False)+"\n")
    print("Read", len(out["rows"]), "official evaluations.")
