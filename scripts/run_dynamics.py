"""Experiment 7d: reservoir dynamics at each wiring's own best hyperparameters.

Hypothesis: the connectome's spectral radius is carried by a small dense reciprocal core. After rescaling, most
neurons then couple weakly, so the effective reservoir is smaller (low-dimensional states) and memory is short.

Per subject, seed and wiring, with the (rho, leak, input_scale) that experiment 4/5 tuning chose for that subject
and seed (fro norm, raw CSVs under --tuned-root):
  static (W only)
    lead_neff        1 / (n * IPR) of the leading eigenvector (IPR = sum v^4 / (sum v^2)^2): fraction of
                     neurons it effectively spreads over (1 = uniform, 1/n = one neuron)
    top10_neff       the same, mean over the 10 eigenvalues with largest modulus
    lead_top10_mass  share of the leading eigenvector's mass on its top 10% neurons
    core_reciprocity reciprocity of the edges among those top-10% neurons
    core_density     edge density among them, relative to the whole subnet's density
  EEG-driven states (session 0, CSP envelopes, as in the decoding runs)
    pr_all, pr_out   participation ratio (sum lambda)^2 / sum lambda^2 of the state covariance over trials x time,
                     all neurons / readout neurons only; pr_*_frac divides by the number of neurons
    pr_feat          participation ratio of the readout features (last 15% of each trial) over trials
    active_frac      fraction of neurons whose state std is at least 10% of the median std of the top decile
  linear memory capacity (one i.i.d. uniform input into the input neurons, same hyperparameters)
    mc_out, mc_all   sum over delays 1..60 steps (2.4 s at 25 Hz) of the squared correlation between u(t - k) and
                     its ridge reconstruction from readout / all neurons (2000 train, 1000 test steps)
    mc_out_half      delay (steps) at which the readout's memory curve drops below 0.5

  python scripts/run_dynamics.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --tuned-root results \
      --out results/exp7/dynamics/sensorimotor_1000/s1.csv
"""
import argparse
from pathlib import Path

import mne
import numpy as np
import pandas as pd
import scipy.sparse as sp
from sklearn.linear_model import Ridge

from flyres.connectome import Subnet, cell_groups
from flyres.esn import Reservoir
from flyres.eeg import CSPProjector, Standardizer, band_envelopes, load_bci2a
from flyres.nulls import make_wiring

MAX_DELAY, WASH, N_TR, N_TE = 60, 200, 2000, 1000


def pr(C):
    ev = np.clip(np.linalg.eigvalsh(C), 0, None)
    return float(ev.sum() ** 2 / (ev ** 2).sum()) if ev.any() else 0.0


def static_stats(W):
    n = W.shape[0]
    ev, V = np.linalg.eig(W.toarray())
    order = np.argsort(-np.abs(ev))
    P = np.abs(V[:, order[:10]]) ** 2
    P /= P.sum(0, keepdims=True)
    neff = 1.0 / (n * (P ** 2).sum(0))
    v = P[:, 0]
    top = np.argsort(-v)[: max(2, n // 10)]
    B = (W != 0).astype(float).tocsr()
    Bc = B[top][:, top]
    return dict(lead_neff=float(neff[0]), top10_neff=float(neff.mean()), lead_top10_mass=float(v[top].sum()),
                core_reciprocity=float(Bc.multiply(Bc.T).sum() / max(Bc.sum(), 1)),
                core_density=float((Bc.sum() / len(top) ** 2) / (B.sum() / n ** 2)))


def memory_capacity(W, sub, cfg, norm, seed):
    rng = np.random.default_rng(10_000 + seed)
    u = rng.uniform(-1, 1, WASH + N_TR + N_TE)
    res = Reservoir(W, sub.input_idx, 1, rho=cfg["rho"], leak=cfg["leak"], input_scale=cfg["input_scale"],
                    seed=seed, norm=norm)
    S = res.run(u[None, :, None])[0].astype(np.float64)
    out = {}
    for name, idx in [("out", sub.output_idx), ("all", np.arange(sub.n))]:
        X = S[:, idx]
        curve = []
        for k in range(1, MAX_DELAY + 1):
            t = np.arange(WASH, len(u))
            tr, te = t[:N_TR], t[N_TR:]
            m = Ridge(alpha=1e-4 * len(idx)).fit(X[tr], u[tr - k])
            r = np.corrcoef(m.predict(X[te]), u[te - k])[0, 1]
            curve.append(0.0 if not np.isfinite(r) else r ** 2)
        curve = np.array(curve)
        out[f"mc_{name}"] = float(curve.sum())
        if name == "out":
            below = np.flatnonzero(curve < 0.5)
            out["mc_out_half"] = int(below[0]) if len(below) else MAX_DELAY
            out["mc_out_curve"] = " ".join(f"{c:.3f}" for c in curve)
    return out


def tuned_table(root, subnet, subject, norm, folders=None):
    folders = folders or [f"exp4_{norm}", f"exp5_{norm}"]
    frames = [pd.read_csv(f) for d in folders for f in Path(root).glob(f"{d}/decoding/{subnet}/s{subject}.csv")]
    if not frames:
        raise FileNotFoundError(f"no tuning results for {subnet} subject {subject} under {root} in {folders}")
    d = pd.concat(frames)
    d = d[(d.model == "reservoir") & (d.corruption == "clean")]
    return d.set_index(["seed", "wiring"])[["rho", "leak", "input_scale"]]


def main():
    mne.set_log_level("WARNING")
    p = argparse.ArgumentParser()
    p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 10)))
    p.add_argument("--subnet", required=True)
    p.add_argument("--wirings", nargs="+", default=["connectome", "degree_preserving", "reciprocity_preserving",
                                                    "shuffled_weights", "erdos_renyi"])
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    p.add_argument("--norm", default="fro", choices=["radius", "fro"])
    p.add_argument("--tuned-root", default="results", help="folder holding exp4_<norm>/ and exp5_<norm>/")
    p.add_argument("--tuned-folders", nargs="+", default=None,
                   help="result folders under --tuned-root to read tuned configs from (default: exp4_<norm> exp5_<norm>)")
    p.add_argument("--max-trials", type=int, default=288, help="session-0 trials used for the state statistics")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    sub = Subnet.load(a.subnet)
    groups = cell_groups(sub)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    static_cache = {}
    for s in a.subjects:
        X, y, sess, _ = load_bci2a(s)
        tr = sess == sess.min()
        proj = CSPProjector().fit(X[tr], y[tr])
        F = band_envelopes(proj.transform(X[tr]))
        Ftr = Standardizer().fit(F).transform(F)[: a.max_trials]
        table = tuned_table(a.tuned_root, sub.name, s, a.norm, a.tuned_folders)
        for seed in a.seeds:
            for w in a.wirings:
                if (seed, w) not in table.index:
                    print("no tuned config for", s, seed, w, flush=True)
                    continue
                cfg = table.loc[(seed, w)].to_dict()
                W = make_wiring(w, sub.W, seed=seed, groups=groups, io=(sub.input_idx, sub.output_idx))
                key = (w, seed if w != "connectome" else 0)
                if key not in static_cache:
                    static_cache[key] = static_stats(sp.csr_matrix(W))
                res = Reservoir(W, sub.input_idx, Ftr.shape[-1], rho=cfg["rho"], leak=cfg["leak"],
                                input_scale=cfg["input_scale"], seed=seed, norm=a.norm)
                S = res.run(Ftr)
                flat = S.reshape(-1, sub.n).astype(np.float64)
                sd = flat.std(0)
                ref = np.median(np.sort(sd)[-max(1, sub.n // 10):])
                k = max(1, int(round(0.15 * S.shape[1])))
                feat = S[:, -k:, :][:, :, sub.output_idx].mean(1)
                r = dict(subject=s, seed=seed, wiring=w, subnet=sub.name, norm=a.norm, **cfg,
                         eff_radius=cfg["rho"] * res.unit_radius, **static_cache[key],
                         pr_all=pr(np.cov(flat.T)), pr_out=pr(np.cov(flat[:, sub.output_idx].T)),
                         pr_feat=pr(np.cov(feat.T)), active_frac=float((sd >= 0.1 * ref).mean()) if ref > 0 else 0.0)
                r["pr_all_frac"] = r["pr_all"] / sub.n
                r["pr_out_frac"] = r["pr_out"] / len(sub.output_idx)
                r.update(memory_capacity(W, sub, cfg, a.norm, seed))
                rows.append(r)
                print(s, seed, w, {k_: round(v, 3) for k_, v in r.items() if isinstance(v, float)}, flush=True)
            pd.DataFrame(rows).to_csv(out, index=False)


if __name__ == "__main__":
    main()
