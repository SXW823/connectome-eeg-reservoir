"""Does it matter that CSP and z-scores were fitted before the cross-validation folds were split?

The main runs fit CSP and z-scores once on all training trials, so the cross-validation scores used for tuning are optimistic (the test trials
are never involved). Here both are refitted inside every fold and all hyperparameters are tuned again on the same 66-point grid. The final fit and
the test are unchanged. BCI IV 2a, 500 neurons, seeds 0-2; the comparison uses the recorded main runs with the same subjects and seeds.

  python scripts/check_csp_folds.py --run        # about 40 minutes on 4 cores, needs data/subnets
  python scripts/check_csp_folds.py              # comparison only
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import argparse
import itertools
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp

ROOT = Path(__file__).resolve().parents[1]
RHO, LEAK, SCALE = [0.2, 0.3, 0.5, 0.8, 0.95, 1.1, 1.3, 1.6, 2.0, 2.5, 3.2], [0.1, 0.3, 0.6], [0.3, 1.0]
SEEDS = (0, 1, 2)
NETS = {"sensorimotor_500": ["connectome", "degree_preserving", "hops_short", "hops_short_sham"],
        "central_complex_500": ["connectome", "degree_preserving", "shuffled_weights"]}
CONTRASTS = [("sensorimotor_500", "degree_preserving", "connectome"), ("sensorimotor_500", "hops_short", "hops_short_sham"),
             ("central_complex_500", "degree_preserving", "connectome"), ("central_complex_500", "shuffled_weights", "connectome")]
KEYS = ["subnet", "subject", "seed", "wiring"]


def tail_states(M, Win, io, F, leak, scale, tail=0.15):
    """Mean readout state over the last 15% of the trial; same dynamics as flyres.esn.Reservoir with norm="fro", in single precision."""
    B, T, _ = F.shape
    k = max(1, int(round(tail * T)))
    x, acc = np.zeros((B, M.shape[0]), np.float32), np.zeros((B, len(io[1])))
    drive = (scale * (F @ Win.T)).astype(np.float32)
    for t in range(T):
        pre = np.asarray(x @ M)
        pre[:, io[0]] += drive[:, t]
        x = np.float32(1 - leak) * x + np.float32(leak) * np.tanh(pre)
        if t >= T - k:
            acc += x[:, io[1]]
    return acc / k


@lru_cache(maxsize=1)
def load(s, dataset="bci2a"):
    from flyres.eeg import LOADERS
    X, y, sess, _ = LOADERS[dataset](s)
    tr = sess == sess.min()
    return X[tr], y[tr], X[~tr], y[~tr]


def encode(X_fit, y_fit, *Xs):
    """CSP and z-scores fitted on X_fit, applied to each of Xs."""
    from flyres.eeg import CSPProjector, Standardizer, band_envelopes
    csp = CSPProjector().fit(X_fit, y_fit)
    feat = lambda X: band_envelopes(csp.transform(X))
    z = Standardizer().fit(feat(X_fit))
    return [z.transform(feat(X)) for X in Xs]


def fold_features(X, y, seed):
    """Folds as in flyres.decoder.tune, and the features of all trials encoded once per fold: (4 * trials, time, features)."""
    from sklearn.model_selection import StratifiedKFold
    folds = list(StratifiedKFold(4, shuffle=True, random_state=seed).split(np.zeros((len(y), 1)), y))
    return folds, np.concatenate([encode(X[tr], y[tr], X)[0] for tr, _ in folds]).astype(np.float32)


def tune_refit(W, io, folds, F, y, seed):
    """Best grid point (first maximum, as in flyres.decoder.tune) when CSP and z-scores are refitted inside every fold."""
    from sklearn.linear_model import RidgeClassifierCV
    from flyres.decoder import ALPHAS
    n = len(y)
    Wh = (W / np.sqrt((W.data ** 2).sum() / W.shape[0])).astype(np.float32).T
    Wh = Wh.toarray() if W.nnz > 0.03 * W.shape[0] ** 2 else Wh.tocsr()
    Win = np.random.default_rng(seed).uniform(-1, 1, (len(io[0]), F.shape[-1])).astype(np.float32)
    best = (-1.0, None)
    for rho, leak, scale in itertools.product(RHO, LEAK, SCALE):
        S = tail_states(Wh * np.float32(rho), Win, io, F, leak, scale)
        cv = np.mean([(RidgeClassifierCV(alphas=ALPHAS).fit(S[k * n + tr], y[tr]).predict(S[k * n + va]) == y[va]).mean()
                      for k, (tr, va) in enumerate(folds)])
        if cv > best[0]:
            best = (cv, dict(rho=rho, leak=leak, input_scale=scale))
    return best


def test_score(W, io, cfg, Ftr, y, Fte, yte, seed):
    from flyres.decoder import ReservoirConfig, ReservoirDecoder
    dec = ReservoirDecoder(W, *io, Ftr.shape[-1], ReservoirConfig(**cfg, readout="output", feature="final", norm="fro"), seed=seed)
    return dec.fit(Ftr, y).score(Fte, yte)


def job(a):
    import mne
    from flyres.connectome import Subnet
    from flyres.nulls import make_wiring
    mne.set_log_level("ERROR")
    s, seed, net, w, subnets = a
    X, y, Xte, yte = load(s)
    sub = Subnet.load(Path(subnets) / net)
    io = (np.asarray(sub.input_idx), np.asarray(sub.output_idx))
    W = sp.csr_matrix(make_wiring(w, sub.W, seed=seed, io=io))
    cv, cfg = tune_refit(W, io, *fold_features(X, y, seed), y, seed)
    Ftr, Fte = encode(X, y, X, Xte)
    return dict(subnet=net, subject=s, seed=seed, wiring=w, cv=cv, **cfg, acc=test_score(W, io, cfg, Ftr, y, Fte, yte, seed))


def compare(runs, out):
    from scipy.stats import wilcoxon
    from analyze_exp8 import boot
    files = [f for d in ("exp4/exp4_fro", "exp9", "exp10") for n in NETS for f in sorted((ROOT / f"bluebear_results_{d}").glob(f"decoding/{n}/s*.csv"))]
    main = pd.concat([pd.read_csv(f) for f in files])
    main = main[(main.corruption == "clean") & (main.model == "reservoir")].drop_duplicates(KEYS)
    m = runs.merge(main[KEYS + ["acc", "rho", "leak", "input_scale", "grid_cv_best"]], on=KEYS, suffixes=("", "_main"), validate="1:1")
    assert len(m) == len(runs) == 9 * len(SEEDS) * sum(map(len, NETS.values()))
    same = np.mean([(m[c] == m[c + "_main"]) for c in ("rho", "leak", "input_scale")], axis=0) == 1
    rng, rows = np.random.default_rng(0), []
    for net, w, ref in CONTRASTS:
        t = m[m.subnet == net].groupby(["subject", "wiring"])[["acc_main", "acc"]].mean().unstack()
        d = {k: 100 * (t[k][w] - t[k][ref]).values for k in ("acc_main", "acc")}
        for name, v in (("before the split (main runs)", d["acc_main"]), ("inside each fold", d["acc"]), ("change", d["acc"] - d["acc_main"])):
            lo, hi = boot(v, rng)
            rows.append(dict(subnet=net, contrast=f"{w} - {ref}", fitted=name, diff=v.mean(), ci_lo=lo, ci_hi=hi, wins=int((v > 0).sum()), n=len(v),
                             p=wilcoxon(np.round(v, 7)).pvalue))
    acc = 100 * m.groupby(["subnet", "wiring"])[["acc_main", "acc", "grid_cv_best", "cv"]].mean()
    text = "\n".join(["# CSP and z-scores fitted before or inside the cross-validation folds\n", __doc__.split("\n\n")[1] + "\n",
                      f"Same hyperparameters chosen in {100 * same.mean():.0f}% of {len(m)} runs.\n",
                      "## Contrasts on the test session (points, subject means over seeds 0-2, 95% bootstrap CI, uncorrected two-sided Wilcoxon)\n",
                      pd.DataFrame(rows).round(4).to_markdown(index=False), "",
                      "## Mean accuracy (%): test and best cross-validation score, main runs and refitted\n",
                      acc.round(2).rename(columns=dict(acc_main="test, main", acc="test, refitted", grid_cv_best="CV, main", cv="CV, refitted")).to_markdown(), ""])
    (out / "README.md").write_text(text)
    print(text)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--run", action="store_true")
    p.add_argument("--subnets", default="data/subnets")
    p.add_argument("--out", default=str(ROOT / "docs/csp_folds"))
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    if a.run:
        jobs = [(s, k, n, w, a.subnets) for s in range(1, 10) for k in SEEDS for n, ws in NETS.items() for w in ws]
        with Pool(4) as pool:
            pd.DataFrame(pool.map(job, jobs, 1)).to_csv(out / "runs.csv", index=False)
    compare(pd.read_csv(out / "runs.csv"), out)
