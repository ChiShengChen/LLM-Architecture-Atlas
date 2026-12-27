"""Same 512 observations at each origin. No downstream training."""
import numpy as np
import torch
from .core import DATA, checkpoint, save, timing


def windows(y, season, start, end, h):
    assert start >= 512 and season <= 512 and end <= len(y) and h <= 64
    origins = np.arange(start, end - h + 1, h)
    past = np.stack([y[t-512:t] for t in origins])
    future = np.stack([y[t:t+h] for t in origins])
    return past, future, origins


def scores(target, pred, scale, quantiles=None):
    err = target - pred
    row = dict(mae=np.abs(err).mean(), rmse=np.sqrt(np.mean(err**2)),
               mase=(np.abs(err) / scale[:, None]).mean())
    if quantiles is not None:
        lo, mid, hi = quantiles
        d = target[:, None, :] - np.stack([lo, mid, hi], axis=1)
        tau = np.array([.1, .5, .9])[None, :, None]
        row.update(coverage80=np.mean((lo <= target) & (target <= hi)),
                   width80=np.mean(hi-lo), crossings=np.mean((lo > mid) | (mid > hi)),
                   pinball_3=np.maximum(d*tau, d*(tau-1)).mean())
    return row


@torch.inference_mode()
def main():
    from chronos import BaseChronosPipeline
    from tsfm_public.models.tinytimemixer import TinyTimeMixerForPrediction
    torch.manual_seed(2026)
    models = {}
    for size in ["tiny", "mini"]:
        pipeline = BaseChronosPipeline.from_pretrained(str(checkpoint("amazon/chronos-bolt-"+size)),
            local_files_only=True, torch_dtype=torch.float32, device_map="cpu")
        assert np.allclose(pipeline.quantiles, np.arange(1, 10)/10)
        models["bolt_"+size] = pipeline
    ttm, info = TinyTimeMixerForPrediction.from_pretrained(
        str(checkpoint("ibm-granite/granite-timeseries-ttm-r2")), local_files_only=True,
        output_loading_info=True)
    assert not info["missing_keys"] and not info["unexpected_keys"], info
    ttm.eval()
    report, trace = [], []
    for db in ("ETTh1", "ETTh2", "ETTm1", "ETTm2"):
        y = np.loadtxt(DATA / (db+".csv"), delimiter=",", skiprows=1, usecols=[7])
        mult = 1 if db[3] == "h" else 4
        s = 24*mult
        for h in (24, 48):
            past, truth, origins = windows(y, s, 16*30*s, 20*30*s, h)
            scale = np.abs(past[:, s:] - past[:, :-s]).mean(1)
            assert scale.min() > 0
            x = torch.tensor(past, dtype=torch.float32)
            preds = {"last": np.repeat(past[:, -1:], h, axis=1),
                     "season": past[:, -s:][:, np.arange(h) % s]}
            preds["ttm"] = torch.cat([ttm(past_values=b.unsqueeze(-1)).prediction_outputs[:, :h, 0]
                                      for b in x.split(64)]).numpy()
            qs = {}
            for key, model in models.items():
                q = torch.cat([model.predict(b, prediction_length=h) for b in x.split(64)])
                qs[key] = q[:, [0, 4, 8], :].permute(1, 0, 2).numpy()
                preds[key] = qs[key][1]
            for key, pred in preds.items():
                assert truth.shape == pred.shape and np.isfinite(pred).all()
                report.append(dict(dataset=db, horizon=h, origins=len(origins), model=key,
                                   **scores(truth, pred, scale, qs.get(key))))
            # Date-ordered errors only. No target values or raw series.
            trace.append(dict(dataset=db, horizon=h, start=int(origins[0]),
                 abs_errors={k:np.abs(truth-v).mean(1).round(6).tolist() for k,v in preds.items()}))
            print(db, h, [round(r["mae"], 4) for r in report[-5:]], flush=True)
    one = x[:1]
    ms = {key: timing(lambda: m.predict(one, prediction_length=48)) for key,m in models.items()}
    ms["ttm"] = timing(lambda: ttm(past_values=one.unsqueeze(-1)))
    save("forecast", dict(rows=report, batch1_48=ms, origin_mae=trace))


if __name__ == "__main__":
    main()
