"""Main experiment: per subject, train on session 0 and test on session 1 (clean and corrupted test data).

Every wiring is tuned separately on the training session with the same grid. Results go to one CSV row per
(subject, model, wiring, seed, corruption).

Example:
  python scripts/run_decoding.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --seeds 0 1 2 --out results/s1.csv
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from flyres.connectome import Subnet, cell_groups
from flyres.decoder import DEFAULT_GRID, ReservoirDecoder, tune
from flyres.eeg import CSPProjector, Standardizer, add_gaussian_noise, add_surrogate_noise, band_envelopes, drop_channels, LOADERS
from flyres.nulls import make_wiring

CORRUPTIONS = [("clean", None),
               ("eeg_noise_10dB", ("surrogate", 10)), ("eeg_noise_5dB", ("surrogate", 5)),
               ("eeg_noise_0dB", ("surrogate", 0)), ("eeg_noise_-5dB", ("surrogate", -5)),
               ("white_noise_30dB", ("noise", 30)), ("white_noise_20dB", ("noise", 20)),
               ("drop_10pct_ch", ("drop", 0.1))]


def corrupt(X, spec, seed):
    if spec is None:
        return X
    kind, v = spec
    if kind == "surrogate":
        return add_surrogate_noise(X, v, seed)
    return add_gaussian_noise(X, v, seed) if kind == "noise" else drop_channels(X, v, seed)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 10)))
    p.add_argument("--dataset", default="bci2a", choices=sorted(LOADERS))
    p.add_argument("--subnet", required=True)
    p.add_argument("--wirings", nargs="+",
                   default=["connectome", "degree_preserving", "shuffled_weights", "erdos_renyi", "no_recurrence"])
    p.add_argument("--readout", default="output", choices=["all", "output"],
                   help="output = read only descending/motor neurons, so the EEG must travel through the network")
    p.add_argument("--feature", default="final", choices=["final", "windows"],
                   help="final = readout sees only the last 15%% of the trial, so the reservoir must remember")
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    p.add_argument("--baselines", nargs="*", default=["csp_lda", "eegnet"],
                   help="pass no names (--baselines) to skip them, e.g. when they were already run")
    p.add_argument("--eegnet-epochs", type=int, default=300)
    p.add_argument("--n-train", type=int, default=0, help="trials per class for few-shot training (0 = all)")
    p.add_argument("--input", default="csp", choices=["csp", "envelope"],
                   help="reservoir input: band envelopes of CSP sources (default) or of raw channels")
    p.add_argument("--arm", action="store_true", help="also evaluate MuJoCo reaching on the clean test set")
    p.add_argument("--rho", type=float, nargs="+", default=None,
                   help="spectral-radius grid (default: decoder.DEFAULT_GRID)")
    p.add_argument("--norm", default="radius", choices=["radius", "fro"],
                   help="scale W by its spectral radius (default) or by its Frobenius norm / sqrt(n)")
    p.add_argument("--kwta", type=float, default=0.0,
                   help="k-WTA on --kwta-group: fraction kept active each step (0 = off)")
    p.add_argument("--kwta-group", default="Kenyon_Cell")
    p.add_argument("--tag", default="", help="free label stored in every row (e.g. the k-WTA setting)")
    p.add_argument("--out", required=True)
    a = p.parse_args()

    sub = Subnet.load(a.subnet)
    groups = cell_groups(sub)
    kwta_idx = np.flatnonzero(groups == a.kwta_group) if a.kwta else None
    grid = dict(DEFAULT_GRID, rho=a.rho) if a.rho else None
    rows = []
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    for s in a.subjects:
        X, y, sess, classes = LOADERS[a.dataset](s)
        tr, te = sess == sess.min(), sess != sess.min()
        Xtr, ytr, Xte, yte = X[tr], y[tr], X[te], y[te]
        for seed in a.seeds:
            rng = np.random.default_rng(seed)
            if a.n_train:
                keep = np.concatenate([rng.choice(np.flatnonzero(ytr == c), a.n_train, replace=False) for c in range(4)])
                Xs, ys = Xtr[keep], ytr[keep]
            else:
                Xs, ys = Xtr, ytr
            Xte_c = {name: corrupt(Xte, spec, seed) for name, spec in CORRUPTIONS}
            if a.input == "csp":
                proj = CSPProjector().fit(Xs, ys)
                feat = lambda X_: band_envelopes(proj.transform(X_))
            else:
                feat = band_envelopes
            st = Standardizer().fit(feat(Xs))
            Ftr = st.transform(feat(Xs))
            Fte = {name: st.transform(feat(Xc)) for name, Xc in Xte_c.items()}
            base = dict(dataset=a.dataset, subject=s, seed=seed, n_train=len(ys), subnet=sub.name, readout=a.readout, feature=a.feature, input=a.input,
                        norm=a.norm, kwta=a.kwta, tag=a.tag)
            for w in a.wirings:
                t0 = time.time()
                W = make_wiring(w, sub.W, seed=seed, groups=groups, io=(sub.input_idx, sub.output_idx))
                cfg, grid_rows = tune(W, sub.input_idx, sub.output_idx, Ftr, ys, readout=a.readout, feature=a.feature, seed=seed,
                            norm=a.norm, grid=grid, kwta=a.kwta, kwta_idx=kwta_idx)
                dec = ReservoirDecoder(W, sub.input_idx, sub.output_idx, Ftr.shape[-1], cfg, seed=seed,
                                       kwta_idx=kwta_idx).fit(Ftr, ys)
                cv = np.array([r["cv_acc"] for r in grid_rows])
                wiring_cost = float(np.abs(dec.res.W).sum() * cfg.rho)
                for name, F in Fte.items():
                    row = dict(base, model="reservoir", wiring=w, corruption=name, acc=dec.score(F, yte),
                               rho=cfg.rho, leak=cfg.leak, input_scale=cfg.input_scale,
                               grid_cv_mean=cv.mean(), grid_cv_std=cv.std(), grid_cv_best=cv.max(),
                               edges=int(W.nnz), wiring_cost=wiring_cost, raw_radius=dec.res.raw_radius, unit_radius=dec.res.unit_radius,
                               rho_grid_max=max((grid or DEFAULT_GRID)["rho"]),
                               seconds=time.time() - t0)
                    if a.arm and name == "clean":
                        from flyres.arm import evaluate_reaching
                        row.update(evaluate_reaching(dec.decision_function(F), yte))
                    rows.append(row)
                print(s, seed, w, cfg, f"clean acc={rows[-len(Fte)]['acc']:.3f}", flush=True)
            for b in a.baselines:
                if b == "csp_lda":
                    from flyres.baselines import csp_lda
                    m = csp_lda().fit(Xs, ys)
                else:
                    from flyres.baselines import EEGNetClassifier
                    m = EEGNetClassifier(epochs=a.eegnet_epochs, seed=seed).fit(Xs, ys)
                for name, Xc in Xte_c.items():
                    rows.append(dict(base, model=b, wiring="", corruption=name, acc=float((m.predict(Xc) == yte).mean())))
                print(s, seed, b, f"clean acc={rows[-len(Xte_c)]['acc']:.3f}", flush=True)
            pd.DataFrame(rows).to_csv(out, index=False)
    (out.with_suffix(".args.json")).write_text(json.dumps(vars(a), indent=2))


if __name__ == "__main__":
    main()
