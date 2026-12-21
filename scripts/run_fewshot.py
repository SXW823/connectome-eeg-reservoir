"""Experiment 6a: few-shot learning curves. Train on n trials per class drawn from session 0, test on all of
session 1 (clean). Hyperparameters are not tuned on the few trials: each wiring uses the most common full-data
choice of the OTHER subjects (configs/exp6_tuned_<norm>.csv, see make_exp6_configs.py); only the ridge penalty
is picked (leave-one-out) on the training trials. Every draw is shared by all wirings and baselines (paired).

Draws: for each seed (which fixes the random wiring and input weights) `--draws` independent trial subsets,
so seeds x draws resamples per training size (one per seed at the full size, where all draws are equal).

  python scripts/run_fewshot.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --out results/exp6/fewshot/s1.csv
"""
import argparse
import json
import time
from pathlib import Path

import mne
import numpy as np
import pandas as pd

from flyres.connectome import Subnet
from flyres.eeg import load_bci2a
from flyres.fewshot import FeaturePipeline, borrowed_config, features, make_decoder, stratified_draw
from flyres.nulls import make_wiring

WIRINGS = ["connectome", "degree_preserving", "reciprocity_preserving", "shuffled_weights", "erdos_renyi",
           "no_recurrence"]


def main():
    mne.set_log_level("WARNING")
    p = argparse.ArgumentParser()
    p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 10)))
    p.add_argument("--subnet", required=True)
    p.add_argument("--wirings", nargs="+", default=WIRINGS)
    p.add_argument("--configs", default="configs/exp6_tuned_fro.csv")
    p.add_argument("--norm", default="fro", choices=["radius", "fro"])
    p.add_argument("--readout", default="output", choices=["all", "output"])
    p.add_argument("--feature", default="final", choices=["final", "windows"])
    p.add_argument("--n-per-class", type=int, nargs="+", default=[5, 10, 20, 40, 72])
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--draws", type=int, default=4, help="trial subsets per seed and training size")
    p.add_argument("--inputs", nargs="+", default=["csp", "envelope"], choices=["csp", "envelope"])
    p.add_argument("--baselines", nargs="*", default=["csp_lda", "eegnet"])
    p.add_argument("--eegnet-n", type=int, nargs="*", default=[5, 10, 72], help="training sizes that get EEGNet")
    p.add_argument("--eegnet-draws", type=int, default=1, help="EEGNet runs per seed and size (it is the slow part)")
    p.add_argument("--eegnet-epochs", type=int, default=300)
    p.add_argument("--out", required=True)
    a = p.parse_args()

    sub = Subnet.load(a.subnet)
    table = pd.read_csv(a.configs)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in a.subjects:
        X, y, sess, _ = load_bci2a(s)
        tr, te = sess == sess.min(), sess != sess.min()
        Xtr, ytr, Xte, yte = X[tr], y[tr], X[te], y[te]
        full = int(np.bincount(ytr).max())
        hps = {w: borrowed_config(table, sub.name, w, s) for w in a.wirings}
        for seed in a.seeds:
            Ws = {w: make_wiring(w, sub.W, seed=seed) for w in a.wirings}
            decs = {}  # (input, wiring) -> decoder; the reservoir is fixed per seed, only the readout is refit
            for n in a.n_per_class:
                n_draws = 1 if n >= full else a.draws
                for d in range(n_draws):
                    rng = np.random.default_rng([s, seed, n, d])
                    keep = stratified_draw(ytr, n, rng)
                    Xs, ys = Xtr[keep], ytr[keep]
                    start = len(rows)
                    base = dict(subject=s, seed=seed, draw=d, resample=seed * a.draws + d, n_per_class=n,
                                n_train=len(ys), subnet=sub.name, readout=a.readout, feature=a.feature, norm=a.norm)
                    for inp in a.inputs:
                        fp = FeaturePipeline(inp).fit(Xs, ys)
                        Ftr, Fte = fp.transform(Xs), fp.transform(Xte)
                        for w in a.wirings:
                            t0 = time.time()
                            key = (inp, w)
                            if key not in decs:
                                decs[key] = make_decoder(Ws[w], sub, Ftr.shape[-1], hps[w], a.readout, a.feature,
                                                         a.norm, seed)
                            dec = decs[key]
                            dec.clf.fit(features(dec, Ftr), ys)
                            acc = float((dec.clf.predict(features(dec, Fte)) == yte).mean())
                            rows.append(dict(base, model="reservoir", wiring=w, input=inp, acc=acc, **hps[w],
                                             alpha=float(dec.clf.alpha_), seconds=time.time() - t0))
                    for b in a.baselines:
                        if b == "eegnet" and (n not in a.eegnet_n or d >= a.eegnet_draws):
                            continue
                        t0 = time.time()
                        if b == "csp_lda":
                            from flyres.baselines import csp_lda
                            m = csp_lda().fit(Xs, ys)
                        else:
                            from flyres.baselines import EEGNetClassifier
                            m = EEGNetClassifier(epochs=a.eegnet_epochs, seed=seed).fit(Xs, ys)
                        rows.append(dict(base, model=b, wiring="", input="raw",
                                         acc=float((m.predict(Xte) == yte).mean()), seconds=time.time() - t0))
                    print(s, seed, n, d, {(r["input"], r["wiring"] or r["model"]): round(r["acc"], 3)
                                          for r in rows[start:]}, flush=True)
            pd.DataFrame(rows).to_csv(out, index=False)
    out.with_suffix(".args.json").write_text(json.dumps(vars(a), indent=2))


if __name__ == "__main__":
    main()
