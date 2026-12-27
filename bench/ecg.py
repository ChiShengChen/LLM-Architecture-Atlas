"""Compare a fixed waveform descriptor and frozen HuBERT-ECG. Research only."""
import ast
import csv
import json
import numpy as np
import torch
from safetensors.torch import load_file
from sklearn.metrics import roc_auc_score, average_precision_score, balanced_accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from .core import DATA, checkpoint, save, timing
from .cohort import cohort

LABELS = ["NORM", "MI", "STTC", "CD", "HYP"]


def load_data():
    rows = cohort(DATA/"ptb.csv")
    assert len({r["patient_id"] for r in rows}) == 440
    with (DATA/"scp.csv").open(encoding="utf8") as f:
        mapping = {r[""]:r["diagnostic_class"] for r in csv.DictReader(f) if r["diagnostic_class"]}
    signals, labels, folds = [], [], []
    for r in rows:
        path = DATA / "ecg" / r["filename_lr"]
        lines = path.with_suffix(".hea").read_text().splitlines()
        assert lines[0].split()[1:4] == ["12","100","1000"]
        assert all(line.split()[1:3] == ["16", "1000.0(0)/mV"] for line in lines[1:13])
        assert [s.split()[-1].upper() for s in lines[1:13]] == "I II III AVR AVL AVF V1 V2 V3 V4 V5 V6".split()
        x = np.fromfile(path.with_suffix(".dat"), dtype="<i2").reshape(1000,12)
        assert x.min() > -32768
        signals.append(x.T.astype("float32") / 1000)
        codes = {mapping.get(c) for c in ast.literal_eval(r["scp_codes"])}
        labels.append([label in codes for label in LABELS])
        folds.append(int(r["strat_fold"]))
    return np.stack(signals), np.array(labels, int), np.array(folds)


def descriptor(x):
    q = np.percentile(x, [1,10,50,90,99], axis=-1)
    return np.concatenate([*q, x.std(-1), np.diff(x,axis=-1).std(-1)],axis=1)


def evaluate(features, y, folds):
    tr, val, te = folds <= 8, folds == 9, folds == 10
    result, pred = {}, []
    for j, label in enumerate(LABELS):
        target = y[:,j]
        assert all(set(target[m]) == {0,1} for m in [tr,val,te])
        pipe = make_pipeline(StandardScaler(), LogisticRegression(C=.1, max_iter=1000))
        pipe.fit(features[tr],target[tr])
        pv = pipe.predict_proba(features[val])[:,1]
        thresholds = np.linspace(.05,.95,19)
        opt = max(thresholds, key=lambda t: balanced_accuracy_score(target[val], pv >= t))
        prob = pipe.predict_proba(features[te])[:,1]
        pred.append(prob)
        result[label] = dict(positives=[target[m].sum() for m in [tr,val,te]],
            threshold=opt, auroc=roc_auc_score(target[te],prob),
            ap=average_precision_score(target[te],prob),
            brier=np.mean((target[te]-prob)**2),ba=balanced_accuracy_score(target[te],prob>=opt))
    result["macro"] = {k:np.mean([v[k] for v in result.values()]) for k in ["auroc","ap","brier","ba"]}
    return result, np.array(pred).T


@torch.inference_mode()
def main():
    from transformers import HubertConfig, HubertModel
    path = checkpoint("Edoardo-Coppola/hubert-ecg-small")
    X, y, folds = load_data()
    print("counts", [y[m].sum(0) for m in [folds<=8,folds==9,folds==10]], flush=True)
    model = HubertModel(HubertConfig(**json.loads((path/"config.json").read_text()))).eval()
    state = load_file(path/"model.safetensors")
    exclude = {k for k in state if k.startswith(("final_proj.","label_embedding."))}
    model.load_state_dict({k:v for k,v in state.items() if k not in exclude},strict=True)
    def forward(x):
        return model(x).last_hidden_state.mean(1)
    # PTB-XL low-rate release. Two disjoint 5 s windows, contiguous samples per lead.
    # This adapter deliberately avoids re-decimating after flattening.
    chunks = torch.from_numpy(X.reshape(len(X),12,2,500).transpose(0,2,1,3).copy().reshape(-1,6000))
    z = torch.cat([forward(b) for b in chunks.split(8)]).numpy().reshape(len(X),2,-1).mean(1)
    assert np.isfinite(z).all()
    base, a = evaluate(descriptor(X),y,folds)
    hubert, b = evaluate(z,y,folds)
    test = y[folds==10]
    # Recompute ranks on paired patients, with ties handled as half-wins.
    from scipy.stats import rankdata
    rng = np.random.default_rng(2026)
    ix = rng.integers(len(test),size=(2000,len(test)))
    t = test[ix]
    num = t.sum(1)
    valid = ((num > 0) & (num < len(test))).all(1)
    def boot(p):
        ranks = rankdata(p[ix][valid],axis=1)
        n = num[valid]
        return (((t[valid]*ranks).sum(1)-n*(n+1)/2)/(n*(len(test)-n))).mean(1)
    delta = boot(b)-boot(a)
    save("ecg",dict(split=[240,80,120],descriptor=base,hubert=hubert,
         encoder_ms_5s=timing(lambda:forward(chunks[:1])), encoder_params=sum(p.numel() for p in model.parameters()),
         valid_draws=valid.sum(),macro_auc_paired_ci=np.quantile(delta,[.025,.975]).tolist()))
    print("macro",base["macro"],hubert["macro"],flush=True)


if __name__ == "__main__":
    main()
