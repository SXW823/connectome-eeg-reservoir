"""Experiment 6 helpers: few-shot draws, hyperparameters borrowed from other subjects, Euclidean alignment for
cross-subject training, and chunked reservoir features (so thousands of trials fit in memory)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .decoder import ReservoirConfig, ReservoirDecoder
from .eeg import CSPProjector, Standardizer, band_envelopes

HP_KEYS = ["rho", "leak", "input_scale"]


def stratified_draw(y: np.ndarray, n_per_class: int, rng: np.random.Generator) -> np.ndarray:
    """Indices of n_per_class trials of every class (all trials of a class if it has fewer)."""
    idx = []
    for c in np.unique(y):
        pool = np.flatnonzero(y == c)
        idx.append(pool if n_per_class >= len(pool) else rng.choice(pool, n_per_class, replace=False))
    return np.sort(np.concatenate(idx))


def borrowed_config(table: pd.DataFrame, subnet: str, wiring: str, target: int) -> dict:
    """Most common (rho, leak, input_scale) chosen by full-data tuning on the OTHER subjects (all their seeds).
    The target's own labels never influence its hyperparameters. Ties go to the combination with the higher mean
    inner-CV accuracy, then to the smallest values, so the choice is deterministic."""
    d = table[(table.subnet == subnet) & (table.wiring == wiring) & (table.subject != target)]
    if d.empty:
        raise KeyError(f"no tuned configs for {subnet}/{wiring} without subject {target}")
    g = d.groupby(HP_KEYS).agg(count=("subject", "size"), cv=("grid_cv_best", "mean")).reset_index()
    g = g.sort_values(["count", "cv"] + HP_KEYS, ascending=[False, False, True, True, True])
    best = g.iloc[0]
    return {k: float(best[k]) for k in HP_KEYS}


def euclidean_align(X: np.ndarray) -> np.ndarray:
    """Euclidean alignment (He & Wu 2019): whiten each trial by the inverse square root of the mean spatial
    covariance of the given set. Label-free, applied per subject and session."""
    C = np.einsum("nct,ndt->cd", X, X) / (X.shape[0] * X.shape[2])
    w, V = np.linalg.eigh(C)
    w = np.clip(w, w.max() * 1e-10, None)
    R = (V / np.sqrt(w)) @ V.T
    return np.einsum("cd,ndt->nct", R, X)


class FeaturePipeline:
    """EEG -> (CSP sources ->) log band envelopes -> z-score, all fitted on the training trials only."""

    def __init__(self, input: str = "csp"):
        if input not in ("csp", "envelope"):
            raise ValueError(input)
        self.input = input

    def _env(self, X):
        return band_envelopes(self.proj.transform(X) if self.input == "csp" else X)

    def fit(self, X, y):
        if self.input == "csp":
            self.proj = CSPProjector().fit(X, y)
        self.st = Standardizer().fit(self._env(X))
        return self

    def transform(self, X):
        return self.st.transform(self._env(X))


def make_decoder(W, sub, n_inputs: int, hp: dict, readout: str, feature: str, norm: str, seed: int):
    cfg = ReservoirConfig(**hp, readout=readout, feature=feature, norm=norm)
    return ReservoirDecoder(W, sub.input_idx, sub.output_idx, n_inputs, cfg, seed=seed)


def features(dec: ReservoirDecoder, F: np.ndarray, chunk: int = 256) -> np.ndarray:
    """Reservoir readout features in chunks of trials (trials are independent; the state starts at zero)."""
    return np.concatenate([dec.features(F[i:i + chunk]) for i in range(0, len(F), chunk)])
