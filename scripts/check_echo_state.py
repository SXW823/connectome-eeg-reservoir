"""Do the tuned reservoirs forget their initial state, and do they saturate?  (Echo state check, BCI IV 2a training trials.)

For every subject, subnet, wiring and seed, the reservoir runs at the hyperparameters its tuning chose (raw CSVs), driven by the same EEG
from two initial states: zero (as in all experiments) and uniform random in [-1, 1]. Reported per run:
  dist_rel     distance between the two readout feature vectors (last 15% of the trial), averaged over trials, relative to the
               mean distance between the feature vectors of two different trials (0 = the initial state is forgotten)
  dist_rel_x3  the same when the trial is played three times in a row (slow but complete forgetting makes this much smaller)
  saturated    share of neuron states with |x| > 0.95 during the readout window

  python scripts/check_echo_state.py --subnets-dir data/subnets --subjects 1 2 3 --out docs/echo_state/s1.csv
"""
import argparse
from pathlib import Path

import mne
import numpy as np
import pandas as pd

from flyres.connectome import Subnet
from flyres.eeg import CSPProjector, Standardizer, band_envelopes, load_bci2a
from flyres.esn import Reservoir
from flyres.nulls import make_wiring

ROOTS = ["bluebear_results_exp4/exp4_fro", "bluebear_results_exp9"]
WIRINGS = ["connectome", "degree_preserving", "shuffled_weights", "hops_short"]
NETS = [f"{r}_{n}" for r in ("sensorimotor", "central_complex") for n in (500, 1000, 2000)]


def run(res, U, x0):
    """Same update as Reservoir.run, from a given initial state; returns the last 15% of the trial."""
    x = np.tile(x0, (len(U), 1))
    Wt, drive, out = (res.rho * res.W).T.tocsr(), res.input_scale * (U @ res.Win.T), []
    for t in range(U.shape[1]):
        x = (1 - res.leak) * x + res.leak * np.tanh(x @ Wt + drive[:, t])
        out.append(x)
    k = max(1, int(round(0.15 * 75)))
    return np.stack(out[-k:], 1)


def main():
    mne.set_log_level("WARNING")
    p = argparse.ArgumentParser()
    p.add_argument("--subnets-dir", default="data/subnets")
    p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 10)))
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--trials", type=int, default=40)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    root, rows = Path(__file__).resolve().parents[1], []
    for s in a.subjects:
        X, y, sess, _ = load_bci2a(s)
        X, y = X[sess == sess.min()], y[sess == sess.min()]
        F = band_envelopes(CSPProjector().fit(X, y).transform(X))
        F = Standardizer().fit(F).transform(F)[: a.trials]
        for net in NETS:
            sub = Subnet.load(Path(a.subnets_dir) / net)
            d = pd.concat([pd.read_csv(root / r / f"decoding/{net}/s{s}.csv") for r in ROOTS])
            d = d[(d.model == "reservoir") & (d.corruption == "clean")].drop_duplicates(["seed", "wiring"]).set_index(["seed", "wiring"])
            for seed in a.seeds:
                for w in WIRINGS:
                    c = d.loc[(seed, w)]
                    W = make_wiring(w, sub.W, seed=seed, io=(sub.input_idx, sub.output_idx))
                    res = Reservoir(W, sub.input_idx, F.shape[-1], rho=c.rho, leak=c.leak, input_scale=c.input_scale, seed=seed, norm="fro")
                    x0 = np.random.default_rng(1000 + seed).uniform(-1, 1, sub.n)
                    row = dict(subject=s, subnet=net, seed=seed, wiring=w, rho=c.rho, leak=c.leak, input_scale=c.input_scale,
                               eff_radius=c.rho * res.unit_radius)
                    for name, U in [("dist_rel", F), ("dist_rel_x3", np.concatenate([F] * 3, 1))]:
                        A, B = run(res, U, np.zeros(sub.n)), run(res, U, x0)
                        fa, fb = A.mean(1)[:, sub.output_idx], B.mean(1)[:, sub.output_idx]
                        ref = np.linalg.norm(fa - np.roll(fa, 1, 0), axis=1).mean()
                        row[name] = np.linalg.norm(fa - fb, axis=1).mean() / ref
                        if name == "dist_rel":
                            row["saturated"] = float((np.abs(A) > 0.95).mean())
                    rows.append(row)
        print(s, flush=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
