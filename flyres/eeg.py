"""EEG loading (BCI Competition IV 2a via MOABB), corruption, and envelope features for the reservoir."""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, hilbert, sosfiltfilt

BANDS = {"mu": (8.0, 13.0), "beta": (13.0, 30.0)}
SFREQ = 250.0


def load_bci2a(subject: int, tmin: float = 0.5, tmax: float = 3.5):
    """Return X (trials, 22, samples) in volts, y (int 0..3), session labels, class names.

    Uses MOABB's BNCI2014_001 with 4-class motor imagery (left hand, right hand, feet, tongue), filtered 4-40 Hz.
    Session '0train' and '1test' follow the competition split.
    """
    from moabb.datasets import BNCI2014_001
    from moabb.paradigms import MotorImagery

    ds = BNCI2014_001()
    para = MotorImagery(n_classes=4, fmin=4, fmax=40, tmin=tmin, tmax=tmax, resample=SFREQ)
    X, labels, meta = para.get_data(dataset=ds, subjects=[subject])
    classes = sorted(set(labels))
    y = np.array([classes.index(l) for l in labels])
    return X.astype(np.float64), y, np.asarray(meta["session"], dtype=object), classes


ZHOU_URL = "https://zenodo.org/records/18988317/files/S{:02d}.zip"
ZHOU_CODES = {771: 0, 769: 1, 780: 2, 770: 3}  # feet, left hand, rest, right hand (alphabetical, as in load_bci2a)


def prepare_zhou2020(subject: int, root="data/zhou2020", tmin: float = 0.5, tmax: float = 3.5) -> str:
    """Download one subject of Zhou et al. 2021 (CC-BY 4.0; 20 subjects, imagery of left hand, right hand, feet, and rest)
    and save the epochs of the first two sessions, processed like load_bci2a: 4-40 Hz, 0.5-3.5 s after the cue, 250 Hz.
    Subjects 1-12 have 41 EEG channels, 13-20 have 26 (the EOG columns that follow are dropped)."""
    import io
    import urllib.request
    import zipfile
    from pathlib import Path

    import mne

    out = Path(root) / f"s{subject}.npz"
    if out.exists():
        return str(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    raw_zip = out.parent / f"S{subject:02d}.zip"
    if not raw_zip.exists():
        tmp = raw_zip.with_suffix(".part")
        urllib.request.urlretrieve(ZHOU_URL.format(subject), tmp)
        tmp.rename(raw_zip)
    n_eeg = 41 if subject <= 12 else 26
    Xs, ys, ss = [], [], []
    with zipfile.ZipFile(raw_zip) as z:
        files = sorted(n for n in z.namelist() if n.endswith(".npz"))
        folders = sorted({str(Path(n).parent) for n in files})
        for k, folder in enumerate(folders[:2]):
            for name in (n for n in files if str(Path(n).parent) == folder):
                with np.load(io.BytesIO(z.read(name)), allow_pickle=False) as d:
                    sig, marks, fs = d["signal"][:, :n_eeg].T.astype(float), d["MarkOnSignal"], float(np.ravel(d["SampleRate"])[0])
                if np.abs(sig).max() > 1e-3:  # stored in microvolts
                    sig = sig * 1e-6
                raw = mne.io.RawArray(sig, mne.create_info(n_eeg, fs, "eeg"), verbose="ERROR")
                raw.filter(4, 40, method="iir", verbose="ERROR")
                ev = np.array([[int(t), 0, ZHOU_CODES[int(c)] + 1] for t, c in marks if int(c) in ZHOU_CODES])
                ep = mne.Epochs(raw, ev, tmin=tmin, tmax=tmax, baseline=None, proj=False, preload=True, verbose="ERROR")
                ep.resample(SFREQ, verbose="ERROR")
                Xs.append(ep.get_data(copy=False)); ys.append(ep.events[:, 2] - 1); ss += [f"{k}"] * len(ep)
    np.savez(out, X=np.concatenate(Xs).astype(np.float32), y=np.concatenate(ys), session=np.array(ss),
             folders=np.array(folders[:2]))
    return str(out)


def load_zhou2020(subject: int, root="data/zhou2020"):
    """Same return values as load_bci2a. Session '0' is for training and '1' for testing."""
    with np.load(prepare_zhou2020(subject, root), allow_pickle=False) as d:
        return d["X"].astype(np.float64), d["y"], d["session"].astype(object), ["feet", "left_hand", "rest", "right_hand"]


HGD_URL = "https://web.gin.g-node.org/robintibor/high-gamma-dataset/raw/master/data/train/{}.edf"
HGD_CLASSES = ["feet", "left_hand", "rest", "right_hand"]
# the 44 sensors over the motor cortex used by the authors of the data set
HGD_SENSORS = ("FC5 FC1 FC2 FC6 C3 C4 CP5 CP1 CP2 CP6 FC3 FCz FC4 C5 C1 C2 C6 CP3 CPz CP4 FFC5h FFC3h FFC4h FFC6h FCC5h FCC3h FCC4h FCC6h "
               "CCP5h CCP3h CCP4h CCP6h CPP5h CPP3h CPP4h CPP6h FFC1h FFC2h FCC1h FCC2h CCP1h CCP2h CPP1h CPP2h").split()


def prepare_highgamma(subject: int, root="data/highgamma", tmin: float = 0.5, tmax: float = 3.5, n_part: int = 288) -> str:
    """Download the training recording of one subject of the High-Gamma Dataset (Schirrmeister et al. 2017, CC-BY 4.0; 14 subjects, executed
    left hand, right hand and feet movements, and rest) and save epochs processed like load_bci2a: 4-40 Hz, 0.5-3.5 s after the cue, 250 Hz.
    Session '0' (training) is the first min(288, n // 2) trials in time and session '1' (testing) the last as many."""
    import urllib.request
    from pathlib import Path

    import mne

    out = Path(root) / f"s{subject}.npz"
    if out.exists():
        return str(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    edf = out.parent / f"{subject}.edf"
    if not edf.exists():
        tmp = edf.with_suffix(".part")
        urllib.request.urlretrieve(HGD_URL.format(subject), tmp)
        tmp.rename(edf)
    raw = mne.io.read_raw_edf(edf, infer_types=True, preload=False, verbose="ERROR")
    raw.pick(HGD_SENSORS).load_data(verbose="ERROR")  # raises if a sensor is missing
    raw.filter(4, 40, method="iir", verbose="ERROR")
    ev, _ = mne.events_from_annotations(raw, {c: i + 1 for i, c in enumerate(HGD_CLASSES)}, verbose="ERROR")
    ev = ev[np.argsort(ev[:, 0], kind="stable")]
    k = min(n_part, len(ev) // 2)
    ep = mne.Epochs(raw, np.concatenate([ev[:k], ev[-k:]]), tmin=tmin, tmax=tmax, baseline=None, proj=False, preload=True, verbose="ERROR")
    assert len(ep) == 2 * k, "an epoch runs past the end of the recording"
    ep.resample(SFREQ, verbose="ERROR")
    np.savez(out, X=ep.get_data(copy=False).astype(np.float32), y=ep.events[:, 2] - 1, session=np.repeat(["0", "1"], k), n_trials=len(ev))
    return str(out)


def load_highgamma(subject: int, root="data/highgamma"):
    """Same return values as load_bci2a. Session '0' is for training and '1' for testing."""
    with np.load(prepare_highgamma(subject, root), allow_pickle=False) as d:
        return d["X"].astype(np.float64), d["y"], d["session"].astype(object), list(HGD_CLASSES)


LOADERS = {"bci2a": load_bci2a, "zhou2020": load_zhou2020, "highgamma": load_highgamma}


def synthetic_mi(n_trials: int = 288, n_ch: int = 22, n_samples: int = 750, n_classes: int = 4, snr: float = 0.5,
                 seed: int = 0):
    """Synthetic motor-imagery-like data for tests: class-specific mu/beta power changes on channel subsets."""
    rng = np.random.default_rng(seed)
    t = np.arange(n_samples) / SFREQ
    y = np.arange(n_trials) % n_classes
    rng.shuffle(y)
    X = rng.standard_normal((n_trials, n_ch, n_samples))
    patterns = rng.random((n_classes, n_ch)) < 0.25
    for i, c in enumerate(y):
        f = rng.uniform(9, 12)
        amp = snr * (1 + patterns[c])
        X[i] += amp[:, None] * np.sin(2 * np.pi * f * t + rng.uniform(0, 2 * np.pi, (n_ch, 1)))
    return X * 1e-5, y


# ---------------- corruption ----------------
def add_gaussian_noise(X: np.ndarray, snr_db: float, seed: int = 0) -> np.ndarray:
    """Add white noise at a given per-channel SNR in dB (signal power measured per trial and channel)."""
    rng = np.random.default_rng(seed)
    p = (X ** 2).mean(-1, keepdims=True)
    noise = rng.standard_normal(X.shape) * np.sqrt(p / 10 ** (snr_db / 10))
    return X + noise


def add_surrogate_noise(X: np.ndarray, snr_db: float, seed: int = 0) -> np.ndarray:
    """Add EEG-like background noise at a given SNR (dB): a phase-randomised surrogate of another random trial.
    The same random phases are used for all channels, so the noise keeps the EEG's power spectrum and spatial
    cross-spectrum but carries no trial-locked class information. Unlike white noise, CSP filters do not
    amplify it out of proportion, so it is the main noise model; white noise is kept as a harsher stress test."""
    rng = np.random.default_rng(seed)
    n, c, t = X.shape
    src = X[rng.permutation(n)]
    Z = np.fft.rfft(src, axis=-1)
    phases = np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 1, Z.shape[-1])))
    phases[..., 0] = 1.0
    N = np.fft.irfft(Z * phases, n=t, axis=-1)
    ps = (X ** 2).mean((1, 2), keepdims=True)
    pn = (N ** 2).mean((1, 2), keepdims=True) + 1e-30
    return X + N * np.sqrt(ps / pn / 10 ** (snr_db / 10))


def drop_channels(X: np.ndarray, frac: float, seed: int = 0) -> np.ndarray:
    """Zero a random fraction of channels (same channels for all trials), as a dead-electrode model."""
    rng = np.random.default_rng(seed)
    X = X.copy()
    k = int(round(frac * X.shape[1]))
    if k:
        X[:, rng.choice(X.shape[1], k, replace=False)] = 0.0
    return X


# ---------------- features ----------------
def band_envelopes(X: np.ndarray, sfreq: float = SFREQ, out_rate: float = 25.0, bands=BANDS) -> np.ndarray:
    """Log band-power envelopes per channel and band, downsampled. Returns (trials, T, n_ch * n_bands)."""
    feats = []
    step = int(round(sfreq / out_rate))
    for lo, hi in bands.values():
        sos = butter(4, [lo, hi], btype="band", fs=sfreq, output="sos")
        env = np.abs(hilbert(sosfiltfilt(sos, X, axis=-1), axis=-1))
        # average in non-overlapping windows
        T = env.shape[-1] // step
        env = env[..., : T * step].reshape(*env.shape[:-1], T, step).mean(-1)
        logenv = np.log(env + 1e-30)
        flat = X.std(-1) == 0  # dead channels -> NaN, imputed by Standardizer.transform
        logenv[flat] = np.nan
        feats.append(logenv)
    F = np.concatenate(feats, axis=1)  # (trials, ch*bands, T)
    return np.transpose(F, (0, 2, 1))


class Standardizer:
    """Per-feature z-scoring with statistics from training trials only."""

    def fit(self, F: np.ndarray) -> "Standardizer":
        self.mu = np.nanmean(F, (0, 1), keepdims=True)
        self.sd = np.nanstd(F, (0, 1), keepdims=True) + 1e-8
        return self

    def transform(self, F: np.ndarray) -> np.ndarray:
        Z = (F - self.mu) / self.sd
        return np.nan_to_num(Z, nan=0.0)  # missing (dead) channels are imputed with the training mean


class CSPProjector:
    """Multi-class CSP spatial filters fitted on training trials (MNE, one-vs-rest). Projects
    (trials, ch, samples) -> (trials, n_components, samples) so the reservoir gets spatially filtered sources."""

    def __init__(self, n_components: int = 8):
        self.n_components = n_components

    def fit(self, X, y):
        from mne.decoding import CSP
        self.csp = CSP(n_components=self.n_components, reg="ledoit_wolf", transform_into="csp_space").fit(X, y)
        return self

    def transform(self, X):
        return self.csp.transform(X)
