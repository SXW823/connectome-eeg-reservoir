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
