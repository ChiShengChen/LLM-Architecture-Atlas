"""Motor imagery features. Data and caches are private to the caller."""
from .core import DATA, WORK
import os
import time

import numpy as np
from scipy.io import loadmat
from scipy.signal import butter, resample_poly, sosfiltfilt

NAMES = "FZ FC3 FC1 FCZ FC2 FC4 C5 C3 C1 CZ C2 C4 C6 CP3 CP1 CPZ CP2 CP4 P1 PZ P2 POZ".split()


def bnci(subject, session):
    f = DATA / "bnci" / f"A{subject:02d}{session}.mat"
    for run in loadmat(f, simplify_cells=True)["data"]:
        if not np.size(run["y"]):
            continue
        assert run["fs"] == 250 and list(run["classes"][:2]) == ["left hand", "right hand"]
        for i, y in zip(run["trial"], run["y"], strict=True):
            # MATLAB 1-based trial onset. Cue at t=2 s. Keep artifact flags unfiltered.
            a = int(i) - 1 + 500
            yield run["X"][a:a+1000, :22].T, int(y) - 1


def physio(subject, run):
    import pyedflib
    filename = DATA / "eeg" / f"S{subject:03d}" / f"S{subject:03d}R{run:02d}.edf"
    assert run in (4, 8, 12)
    with pyedflib.EdfReader(str(filename)) as f:
        labels = [x.upper().strip(".") for x in f.getSignalLabels()]
        ix = [labels.index(s) for s in NAMES]
        assert all(f.getSampleFrequency(i) == 160 and f.getPhysicalDimension(i) == "uV" for i in ix)
        X = np.array([f.readSignal(i) for i in ix])
        for onset, duration, label in zip(*f.readAnnotations(), strict=True):
            if label in ("T1", "T2"):
                assert duration >= 4
                a = round(onset * 160)
                yield X[:, a:a+640], int(label == "T2")


def read(db, subject):
    fs = 250 if db == "bnci" else 160
    sessions = ("T", "E") if db == "bnci" else (4, 8, 12)
    loader = bnci if db == "bnci" else physio
    rows = [(x, y, s) for s, name in enumerate(sessions) for x, y in loader(subject, name)]
    X, y, r = map(np.array, zip(*rows))
    assert X.shape == ((576 if db == "bnci" else 45), 22, 4 * fs)
    assert np.isfinite(X).all()
    X -= X.mean(1, keepdims=True)
    X = sosfiltfilt(butter(4, (1, 40), "bandpass", fs=fs, output="sos"), X, axis=-1)
    return X, fs, dict(y=y, run=r, person=np.full(len(y), subject))


def bands(X, fs):
    covs = []
    for band in [(8, 13), (13, 30)]:
        z = sosfiltfilt(butter(4, band, "bandpass", fs=fs, output="sos"), X)
        z = z - z.mean(-1, keepdims=True)
        covs.append(z @ z.transpose(0, 2, 1) / (z.shape[-1] - 1))
    c = np.stack(covs, axis=1)
    # Shrink to a scaled identity so CAR has a finite matrix logarithm.
    trace = c.trace(axis1=-2, axis2=-1)[..., None, None]
    c = 0.95 * c + 0.05 * trace * np.eye(22) / 22
    w, v = np.linalg.eigh(c)
    if not (w > 0).all():
        raise ValueError("Singular recording")
    L = (v * np.log(w)[:, :, None, :]) @ v.swapaxes(-1, -2)
    i, j = np.triu_indices(22)
    return dict(power=np.log(c.diagonal(axis1=-2, axis2=-1)).reshape(len(X), -1),
                spd=(L[:, :, i, j] * np.where(i == j, 1, np.sqrt(2))).reshape(len(X), -1),
                cov=c.astype(np.float32))


def encoder(name):
    import torch
    if name == "ttm":
        from tsfm_public.models.tinytimemixer import TinyTimeMixerForPrediction
        m, info = TinyTimeMixerForPrediction.from_pretrained(
            str(DATA / "ibm-granite_granite-timeseries-ttm-r2"),
            local_files_only=True, output_loading_info=True)
        assert not info["missing_keys"] and not info["unexpected_keys"]
        m.eval()

        @torch.inference_mode()
        def mix(x, fs):
            # Use the generic single-channel encoder independently on each electrode.
            a = resample_poly(x, 128, fs, axis=-1).astype("float32")
            assert a.shape[1:] == (22, 512)
            rep = []
            for b in torch.from_numpy(a.reshape(-1, 512, 1)).split(128):
                y = m.backbone(past_values=b).last_hidden_state
                assert y.shape[1:] == (1, 8, 192)
                rep.append(y.mean(2))
            return torch.cat(rep).reshape(len(x), 22*192).numpy()
        return mix
    from braindecode.models import CBraMod, EEGPT
    from safetensors.torch import load_file
    torch.manual_seed(2026)
    if name == "cbramod":
        m = CBraMod(n_chans=22, n_times=800, n_outputs=2)
        hz, unit = 200, 100.0
    elif name == "eegpt":
        m = EEGPT(n_chans=22, chs_info=[{"ch_name": s} for s in NAMES], n_times=1024,
                  sfreq=256, n_outputs=2, patch_stride=64, chan_proj_type="none")
        hz, unit = 256, 1000.0
    else:
        raise KeyError(name)
    state = load_file(DATA / f"braindecode_{name}-pretrained" / "model.safetensors")
    missing, extra = m.load_state_dict(state, strict=False)
    assert not extra and all(k.startswith("final_layer.") for k in missing)
    m.eval()

    @torch.inference_mode()
    def extract(x, fs):
        a = torch.from_numpy((resample_poly(x, hz, fs, axis=-1) / unit).astype("float32"))
        chunks = []
        for b in a.split(16):
            z = m(b, return_features=True)["features"]
            if name == "cbramod":
                z = z.mean(2).flatten(1)
            else:
                z = z.mean(1)
            chunks.append(z.numpy())
        return np.vstack(chunks)
    return extract


def extract_all(name, reverse=False):
    extract = None if name == "bands" else encoder(name)
    folder = WORK / "mi_v1" / name
    folder.mkdir(exist_ok=True, parents=True)
    order = [("bnci", 9), ("physio", 32)]
    for db, n in (order[::-1] if reverse else order):
        for subject in (range(n, 0, -1) if reverse else range(1, n + 1)):
            out = folder / f"{db}{subject:02d}.npz"
            if out.exists():
                continue
            t = time.perf_counter()
            X, fs, meta = read(db, subject)
            z = bands(X, fs) if name == "bands" else {name: extract(X, fs)}
            assert all(np.isfinite(v).all() for v in z.values())
            tmp = out.with_suffix(f".{os.getpid()}.tmp.npz")
            np.savez(tmp, **meta, **z)
            tmp.replace(out)
            print(name, db, subject, len(X), round(time.perf_counter()-t, 2), flush=True)


if __name__ == "__main__":
    import sys
    for name in sys.argv[1:] or ["bands", "cbramod", "eegpt", "ttm"]:
        extract_all(name)
