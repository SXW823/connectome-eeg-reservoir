"""H1: lesion robustness. Tune and train each wiring on session 0, then silence a growing fraction of reservoir
neurons and test on session 1, either keeping the trained readout ("frozen") or refitting it ("retrained").

  python scripts/run_pruning.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --out results/prune_s1.csv
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import RidgeClassifierCV

from flyres.connectome import Subnet
from flyres.decoder import ALPHAS, DEFAULT_GRID, ReservoirDecoder, tune
from flyres.eeg import CSPProjector, Standardizer, band_envelopes, load_bci2a
from flyres.nulls import make_wiring

p = argparse.ArgumentParser()
p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 10)))
p.add_argument("--subnet", required=True)
p.add_argument("--wirings", nargs="+", default=["connectome", "degree_preserving", "shuffled_weights", "erdos_renyi"])
p.add_argument("--fractions", type=float, nargs="+", default=[0, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9])
p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
p.add_argument("--readout", default="output", choices=["all", "output"])
p.add_argument("--feature", default="final", choices=["final", "windows"])
p.add_argument("--rho", type=float, nargs="+", default=None, help="spectral-radius grid (default: DEFAULT_GRID)")
p.add_argument("--norm", default="radius", choices=["radius", "fro"])
p.add_argument("--out", required=True)
a = p.parse_args()
sub = Subnet.load(a.subnet)
grid = dict(DEFAULT_GRID, rho=a.rho) if a.rho else None
rows = []
for s in a.subjects:
    X, y, sess, _ = load_bci2a(s)
    tr = sess == sess.min()
    proj = CSPProjector().fit(X[tr], y[tr])
    F = band_envelopes(proj.transform(X))
    st = Standardizer().fit(F[tr])
    Ftr, Fte, ytr, yte = st.transform(F[tr]), st.transform(F[~tr]), y[tr], y[~tr]
    for seed in a.seeds:
        rng = np.random.default_rng(seed)
        # lesions spare input and readout neurons, so every wiring keeps its EEG input and its readout size
        candidates = np.setdiff1d(np.arange(sub.n), np.union1d(sub.input_idx, sub.output_idx))
        order = rng.permutation(candidates)
        for w in a.wirings:
            W = make_wiring(w, sub.W, seed=seed)
            cfg, _ = tune(W, sub.input_idx, sub.output_idx, Ftr, ytr, readout=a.readout, feature=a.feature, seed=seed,
                            norm=a.norm, grid=grid)
            dec = ReservoirDecoder(W, sub.input_idx, sub.output_idx, Ftr.shape[-1], cfg, seed=seed).fit(Ftr, ytr)
            for f in a.fractions:
                dec.res.alive[:] = True
                dec.res.prune(order[: int(f * len(candidates))])
                Ste = dec.features(Fte)
                frozen = float((dec.clf.predict(Ste) == yte).mean())
                re = RidgeClassifierCV(alphas=ALPHAS).fit(dec.features(Ftr), ytr)
                retrained = float((re.predict(Ste) == yte).mean())
                rows.append(dict(subject=s, seed=seed, wiring=w, fraction=f, acc_frozen=frozen, acc_retrained=retrained,
                             norm=a.norm, rho=cfg.rho))
            print(s, seed, w, [round(r["acc_frozen"], 3) for r in rows[-len(a.fractions):]], flush=True)
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(a.out, index=False)
