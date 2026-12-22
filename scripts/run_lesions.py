"""Experiment 7b: cell-type lesions. Which neurons carry the decoding, and is the mushroom body's robustness to
random pruning a property of its cell types or of how its input and readout neurons were chosen?

Per subject, seed and wiring: tune and train on session 0 (as in run_pruning.py), then silence a fraction of one
cell group (Kenyon cells, MBONs, DANs, APL, ...) and test on session 1, with the trained readout kept ("frozen")
and refitted ("retrained"). Every group lesion has a size-matched control that silences the same number of
neurons drawn at random from the whole lesion pool. The same neuron identities are lesioned in every wiring
(rewired nulls keep neuron identity), so connectome and nulls are paired.

Pools: "nonio" spares the EEG-input and readout neurons (as in run_pruning.py); "all" may hit them too.

  python scripts/run_lesions.py --subjects 1 --subnet data/subnets/mushroom_body_1000 --out results/les_s1.csv
"""
import argparse
import time
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from sklearn.linear_model import RidgeClassifierCV

from flyres.connectome import Subnet, cell_groups
from flyres.decoder import ALPHAS, DEFAULT_GRID, ReservoirDecoder, tune
from flyres.eeg import CSPProjector, Standardizer, band_envelopes, load_bci2a
from flyres.nulls import make_wiring


def main():
    mne.set_log_level("WARNING")
    p = argparse.ArgumentParser()
    p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 10)))
    p.add_argument("--subnet", required=True)
    p.add_argument("--wirings", nargs="+", default=["connectome", "degree_preserving"])
    p.add_argument("--fractions", type=float, nargs="+", default=[0.25, 0.5, 1.0])
    p.add_argument("--pools", nargs="+", default=["nonio"], choices=["nonio", "all"])
    p.add_argument("--min-group", type=int, default=5, help="skip groups with fewer neurons in the pool")
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--readout", default="output", choices=["all", "output"])
    p.add_argument("--feature", default="final", choices=["final", "windows"])
    p.add_argument("--rho", type=float, nargs="+", default=None)
    p.add_argument("--norm", default="fro", choices=["radius", "fro"])
    p.add_argument("--kwta", type=float, default=0.0)
    p.add_argument("--kwta-group", default="Kenyon_Cell")
    p.add_argument("--out", required=True)
    a = p.parse_args()

    sub = Subnet.load(a.subnet)
    groups = cell_groups(sub)
    kwta_idx = np.flatnonzero(groups == a.kwta_group) if a.kwta else None
    grid = dict(DEFAULT_GRID, rho=a.rho) if a.rho else None
    io = np.union1d(sub.input_idx, sub.output_idx)
    pools = {"nonio": np.setdiff1d(np.arange(sub.n), io), "all": np.arange(sub.n)}
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in a.subjects:
        X, y, sess, _ = load_bci2a(s)
        tr = sess == sess.min()
        proj = CSPProjector().fit(X[tr], y[tr])
        F = band_envelopes(proj.transform(X))
        st = Standardizer().fit(F[tr])
        Ftr, Fte, ytr, yte = st.transform(F[tr]), st.transform(F[~tr]), y[tr], y[~tr]
        for seed in a.seeds:
            rng = np.random.default_rng(1000 + seed)
            # lesion sets, shared by all wirings: (pool, target, matched_to, fraction, neuron indices)
            plans = []
            for pool in a.pools:
                cand = pools[pool]
                for g in sorted(set(groups[cand])):
                    members = cand[groups[cand] == g]
                    if len(members) < a.min_group:
                        continue
                    for f in a.fractions:
                        k = int(round(f * len(members)))
                        plans.append((pool, g, g, f, rng.choice(members, k, replace=False)))
                        plans.append((pool, "random", g, f, rng.choice(cand, k, replace=False)))
            for w in a.wirings:
                t0 = time.time()
                W = make_wiring(w, sub.W, seed=seed, groups=groups)
                cfg, _ = tune(W, sub.input_idx, sub.output_idx, Ftr, ytr, readout=a.readout, feature=a.feature,
                              seed=seed, norm=a.norm, grid=grid, kwta=a.kwta, kwta_idx=kwta_idx)
                dec = ReservoirDecoder(W, sub.input_idx, sub.output_idx, Ftr.shape[-1], cfg, seed=seed,
                                       kwta_idx=kwta_idx).fit(Ftr, ytr)
                intact = dec.score(Fte, yte)
                base = dict(subject=s, seed=seed, wiring=w, subnet=sub.name, norm=a.norm, kwta=a.kwta, rho=cfg.rho,
                            leak=cfg.leak, input_scale=cfg.input_scale, acc_intact=intact)
                rows.append(dict(base, pool="none", target="none", matched_to="none", fraction=0.0, n_lesioned=0,
                                 n_output_lesioned=0, acc_frozen=intact, acc_retrained=intact))
                for pool, target, matched, f, idx in plans:
                    dec.res.alive[:] = True
                    dec.res.prune(idx)
                    Ste = dec.features(Fte)
                    frozen = float((dec.clf.predict(Ste) == yte).mean())
                    re = RidgeClassifierCV(alphas=ALPHAS).fit(dec.features(Ftr), ytr)
                    rows.append(dict(base, pool=pool, target=target, matched_to=matched, fraction=f,
                                     n_lesioned=len(idx), n_output_lesioned=int(np.isin(idx, sub.output_idx).sum()),
                                     acc_frozen=frozen, acc_retrained=float((re.predict(Ste) == yte).mean())))
                dec.res.alive[:] = True
                print(s, seed, w, f"intact={intact:.3f}", f"{len(plans)} lesions", f"{time.time() - t0:.0f}s", flush=True)
            pd.DataFrame(rows).to_csv(out, index=False)


if __name__ == "__main__":
    main()
