"""Experiment 6b: leave-one-subject-out. The readout is trained on session 0 of the other eight subjects, plus k
labelled calibration trials per class from the target's session 0, and tested on the target's session 1.

Every subject-session is Euclidean-aligned (label-free, He & Wu 2019) before CSP, so the pooled data share one
spatial scale; the target's test session is aligned with its own unlabelled trials. CSP and the z-scoring are
fitted on the pooled training trials. Hyperparameters are borrowed from the other subjects as in run_fewshot.py.

  python scripts/run_loso.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --out results/exp6/loso/s1.csv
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
from flyres.fewshot import FeaturePipeline, borrowed_config, euclidean_align, features, make_decoder, stratified_draw
from flyres.nulls import make_wiring

WIRINGS = ["connectome", "degree_preserving", "reciprocity_preserving", "shuffled_weights", "erdos_renyi",
           "no_recurrence"]
ALL_SUBJECTS = list(range(1, 10))


def load_aligned(s):
    X, y, sess, _ = load_bci2a(s)
    tr, te = sess == sess.min(), sess != sess.min()
    return euclidean_align(X[tr]), y[tr], euclidean_align(X[te]), y[te]


def main():
    mne.set_log_level("WARNING")
    p = argparse.ArgumentParser()
    p.add_argument("--subjects", type=int, nargs="+", default=ALL_SUBJECTS, help="target subjects")
    p.add_argument("--subnet", required=True)
    p.add_argument("--wirings", nargs="+", default=WIRINGS)
    p.add_argument("--configs", default="configs/exp6_tuned_fro.csv")
    p.add_argument("--norm", default="fro", choices=["radius", "fro"])
    p.add_argument("--readout", default="output", choices=["all", "output"])
    p.add_argument("--feature", default="final", choices=["final", "windows"])
    p.add_argument("--k-per-class", type=int, nargs="+", default=[0, 5, 10], help="target calibration trials")
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--draws", type=int, default=2, help="calibration subsets per seed when k > 0")
    p.add_argument("--input", default="csp", choices=["csp", "envelope"])
    p.add_argument("--baselines", nargs="*", default=["csp_lda"])
    p.add_argument("--out", required=True)
    a = p.parse_args()

    sub = Subnet.load(a.subnet)
    table = pd.read_csv(a.configs)
    data = {s: load_aligned(s) for s in ALL_SUBJECTS}
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for t in a.subjects:
        others = [s for s in ALL_SUBJECTS if s != t]
        Xpool = np.concatenate([data[s][0] for s in others]); ypool = np.concatenate([data[s][1] for s in others])
        Xcal_all, ycal_all, Xte, yte = data[t]
        hps = {w: borrowed_config(table, sub.name, w, t) for w in a.wirings}
        for seed in a.seeds:
            Ws = {w: make_wiring(w, sub.W, seed=seed) for w in a.wirings}
            decs = {}
            for k in a.k_per_class:
                for d in range(a.draws if k > 0 else 1):
                    keep = stratified_draw(ycal_all, k, np.random.default_rng([t, seed, k, d])) if k else np.array([], int)
                    Xs = np.concatenate([Xpool, Xcal_all[keep]]); ys = np.concatenate([ypool, ycal_all[keep]])
                    base = dict(subject=t, seed=seed, draw=d, k_per_class=k, n_train=len(ys), subnet=sub.name,
                                input=a.input, readout=a.readout, feature=a.feature, norm=a.norm)
                    start = len(rows)
                    fp = FeaturePipeline(a.input).fit(Xs, ys)
                    Ftr, Fte = fp.transform(Xs), fp.transform(Xte)
                    for w in a.wirings:
                        t0 = time.time()
                        if w not in decs:
                            decs[w] = make_decoder(Ws[w], sub, Ftr.shape[-1], hps[w], a.readout, a.feature, a.norm, seed)
                        dec = decs[w]
                        dec.clf.fit(features(dec, Ftr), ys)
                        acc = float((dec.clf.predict(features(dec, Fte)) == yte).mean())
                        rows.append(dict(base, model="reservoir", wiring=w, acc=acc, **hps[w],
                                         alpha=float(dec.clf.alpha_), seconds=time.time() - t0))
                    for b in a.baselines:
                        from flyres.baselines import csp_lda
                        m = csp_lda().fit(Xs, ys)
                        rows.append(dict(base, model=b, wiring="", acc=float((m.predict(Xte) == yte).mean())))
                    print(t, seed, k, d, {r["wiring"] or r["model"]: round(r["acc"], 3) for r in rows[start:]},
                          flush=True)
            pd.DataFrame(rows).to_csv(out, index=False)
    out.with_suffix(".args.json").write_text(json.dumps(vars(a), indent=2))


if __name__ == "__main__":
    main()
