"""Reservoir decoder: EEG envelopes -> fixed reservoir -> linear readout, with per-wiring hyperparameter tuning."""
from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np
import scipy.sparse as sp
from sklearn.linear_model import RidgeClassifierCV
from sklearn.model_selection import StratifiedKFold

from .esn import Reservoir, state_features

ALPHAS = np.logspace(-4, 4, 9)

DEFAULT_GRID = {
    "rho": [0.5, 0.8, 0.95, 1.1, 1.3, 1.6],
    "leak": [0.1, 0.3, 0.6],
    "input_scale": [0.3, 1.0],
}


@dataclass
class ReservoirConfig:
    rho: float = 0.9
    leak: float = 0.3
    input_scale: float = 1.0
    readout: str = "all"  # "all" neurons or "output" (descending/motor neurons only)
    n_windows: int = 4
    feature: str = "windows"  # "windows" or "final"
    norm: str = "radius"  # how W is scaled before rho: "radius" or "fro" (see esn.Reservoir)
    kwta: float = 0.0  # fraction of the k-WTA group kept active per step (0 = off)


class ReservoirDecoder:
    def __init__(self, W: sp.spmatrix, input_idx, output_idx, n_inputs: int, cfg: ReservoirConfig, seed: int = 0,
                 kwta_idx=None):
        self.cfg = cfg
        self.res = Reservoir(W, input_idx, n_inputs, rho=cfg.rho, leak=cfg.leak, input_scale=cfg.input_scale, seed=seed,
                             norm=cfg.norm, kwta_idx=kwta_idx, kwta_frac=cfg.kwta)
        self.readout_idx = None if cfg.readout == "all" else np.asarray(output_idx)
        self.clf = RidgeClassifierCV(alphas=ALPHAS)

    def features(self, F: np.ndarray) -> np.ndarray:
        return state_features(self.res.run(F), self.readout_idx, self.cfg.n_windows, self.cfg.feature)

    def fit(self, F, y):
        self.clf.fit(self.features(F), y)
        return self

    def decision_function(self, F):
        return self.clf.decision_function(self.features(F))

    def predict(self, F):
        return self.clf.predict(self.features(F))

    def score(self, F, y):
        return float((self.predict(F) == y).mean())


def tune(W, input_idx, output_idx, F, y, grid=None, readout="all", n_splits=4, seed=0, feature="windows",
         norm="radius", kwta=0.0, kwta_idx=None):
    """Pick hyperparameters by inner stratified CV on training data only. Same grid (= same budget) for every wiring.
    Returns (best_cfg, table of all grid points with mean CV accuracy) so sensitivity can be reported."""
    grid = grid or DEFAULT_GRID
    keys = list(grid)
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    rows = []
    for vals in itertools.product(*(grid[k] for k in keys)):
        cfg = ReservoirConfig(**dict(zip(keys, vals)), readout=readout, feature=feature, norm=norm, kwta=kwta)
        dec = ReservoirDecoder(W, input_idx, output_idx, F.shape[-1], cfg, seed=seed, kwta_idx=kwta_idx)
        S = dec.features(F)  # reservoir is fixed, so states are computed once per config
        accs = []
        for tr, va in skf.split(S, y):
            clf = RidgeClassifierCV(alphas=ALPHAS).fit(S[tr], y[tr])
            accs.append((clf.predict(S[va]) == y[va]).mean())
        rows.append({**dict(zip(keys, vals)), "cv_acc": float(np.mean(accs))})
    best = max(rows, key=lambda r: r["cv_acc"])
    cfg = ReservoirConfig(**{k: best[k] for k in keys}, readout=readout, feature=feature, norm=norm, kwta=kwta)
    return cfg, rows
