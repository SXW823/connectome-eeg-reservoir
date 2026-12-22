"""Experiment 14, one subject and one subnetwork: as run_decoding.py, but CSP and z-scores are refitted inside every tuning fold.

  python scripts/run_refit.py --subject 1 --dataset bci2a --subnet data/subnets/sensorimotor_500 --wirings connectome hops_short --out s1.csv

Accuracies go to the CSV only and are never printed (docs/exp14_protocol.md)."""
import argparse
import time
from pathlib import Path

import check_csp_folds as c  # first: sets the number of BLAS threads
import mne
import numpy as np
import pandas as pd
import scipy.sparse as sp

from flyres.connectome import Subnet
from flyres.nulls import make_wiring

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--subject", type=int, required=True)
    p.add_argument("--dataset", default="bci2a")
    p.add_argument("--subnet", required=True)
    p.add_argument("--wirings", nargs="+", required=True)
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--out", required=True)
    a = p.parse_args()
    mne.set_log_level("ERROR")
    sub = Subnet.load(a.subnet)
    io = (np.asarray(sub.input_idx), np.asarray(sub.output_idx))
    X, y, Xte, yte = c.load(a.subject, a.dataset)
    Ftr, Fte = c.encode(X, y, X, Xte)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for seed in a.seeds:
        folds, F = c.fold_features(X, y, seed)
        for w in a.wirings:
            t0 = time.time()
            W = sp.csr_matrix(make_wiring(w, sub.W, seed=seed, io=io))
            cv, cfg = c.tune_refit(W, io, folds, F, y, seed)
            rows.append(dict(dataset=a.dataset, subject=a.subject, seed=seed, n_train=len(y), subnet=sub.name, model="reservoir", wiring=w,
                             corruption="clean", acc=c.test_score(W, io, cfg, Ftr, y, Fte, yte, seed), **cfg, cv=cv, edges=int(W.nnz),
                             seconds=time.time() - t0))
            print(sub.name, a.subject, seed, w, f"{rows[-1]['seconds']:.0f} s", flush=True)
    pd.DataFrame(rows).to_csv(out, index=False)
