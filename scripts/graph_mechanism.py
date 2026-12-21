"""Experiment 7c: graph and linear-dynamics statistics per subnet and wiring, to explain the accuracy gaps.

For every subnet in a folder (or the ones given with --names) and every wiring, computes:
  io_overlap        fraction of readout neurons that also receive EEG input
  direct_in_out     fraction of readout neurons with at least one synapse from an input neuron
  reciprocity       fraction of edges whose reverse edge exists
  hops_in_out       mean shortest path input -> output (over reachable pairs; 0 for shared neurons)
  reach_in_out      fraction of (input, output) pairs that are connected
  scc_frac          fraction of neurons in the largest strongly connected component
  cycle3            directed 3-cycles per edge
  unit_radius_fro   spectral radius of W / (||W||_F / sqrt n), the effective gain under --norm fro
  nonnormality      Henrici departure from normality, sqrt(||W||_F^2 - sum |lambda|^2) / ||W||_F
  out_energy_<rho>  linear leaky system x <- (1-a) x + a rho W_hat x (W_hat = W at unit spectral radius, so the
                    system is stable for rho < 1 in every wiring), a = 0.3, driven by impulses at the input neurons:
                    share of the response energy (summed over 75 steps, 3 s at 25 Hz) that lands on readout neurons
  out_tail_<rho>    the same, counting only responses still present after 60-75 steps (what the final-window
                    readout sees of early input)
  out_rank_<rho>    participation ratio of the singular values of the input -> readout impulse responses,
                    stacked over lags (how many independent input directions reach the readout)

  python scripts/graph_mechanism.py data/subnets docs/results_exp7/graph_mechanism.csv --seeds 0 1 2
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components, shortest_path

from flyres.connectome import Subnet, cell_groups
from flyres.nulls import make_wiring

T, TAIL, LEAK = 75, 15, 0.3


def linear_transfer(W, inp, out, rho, radius):
    n = W.shape[0]
    if radius == 0:
        return dict(energy=0.0, tail=0.0, rank=0.0)
    A = ((1 - LEAK) * sp.identity(n) + LEAK * rho * W / radius).tocsr()
    X = np.zeros((n, len(inp))); X[inp, np.arange(len(inp))] = 1.0
    e_out = e_all = t_out = t_all = 0.0
    H = []
    for t in range(T):
        X = A @ X
        e_all += (X ** 2).sum(); e_out += (X[out] ** 2).sum()
        if t >= T - TAIL:
            t_all += (X ** 2).sum(); t_out += (X[out] ** 2).sum()
        if t % 5 == 4:
            H.append(X[out])
    s = np.linalg.svd(np.concatenate(H, 1), compute_uv=False)
    pr = float(s.sum() ** 2 / (s ** 2).sum()) if s.any() else 0.0
    return dict(energy=e_out / e_all, tail=t_out / t_all if t_all else 0.0, rank=pr)


def stats(W, sub, rhos):
    W = sp.csr_matrix(W, dtype=np.float64)
    B = (W != 0).astype(np.float64).tocsr()
    inp, out = sub.input_idx, sub.output_idx
    D = shortest_path(B.T.tocsr(), indices=inp, unweighted=True)[:, out]
    fin = np.isfinite(D)
    _, lab = connected_components(B, directed=True, connection="strong")
    Bd = B.toarray()
    ev = np.linalg.eigvals(W.toarray())
    fro2 = float((W.data ** 2).sum())
    r = dict(io_overlap=float(np.isin(out, inp).mean()),
             direct_in_out=float((np.asarray(B[out][:, inp].sum(1)).ravel() > 0).mean()),
             reciprocity=float(B.multiply(B.T).sum() / B.sum()) if B.nnz else 0.0,
             hops_in_out=float(D[fin].mean()) if fin.any() else np.nan, reach_in_out=float(fin.mean()),
             scc_frac=float(np.bincount(lab).max() / W.shape[0]),
             cycle3=float(np.trace(Bd @ Bd @ Bd) / 3 / max(B.nnz, 1)),
             unit_radius_fro=float(np.abs(ev).max() / np.sqrt(fro2 / W.shape[0])) if fro2 else 0.0,
             nonnormality=float(np.sqrt(max(fro2 - (np.abs(ev) ** 2).sum(), 0)) / np.sqrt(fro2)) if fro2 else 0.0)
    for rho in rhos:
        lt = linear_transfer(W, inp, out, rho, float(np.abs(ev).max()))
        r.update({f"out_energy_{rho}": lt["energy"], f"out_tail_{rho}": lt["tail"], f"out_rank_{rho}": lt["rank"]})
    return r


def main():
    p = argparse.ArgumentParser()
    p.add_argument("subnets")
    p.add_argument("out")
    p.add_argument("--names", nargs="*", default=None, help="subnet names (default: every *.W.npz in the folder)")
    p.add_argument("--seeds", type=int, nargs="+", default=[0])
    p.add_argument("--wirings", nargs="+", default=["connectome", "reciprocity_preserving", "degree_preserving",
                                                    "shuffled_weights", "erdos_renyi"])
    p.add_argument("--rhos", type=float, nargs="+", default=[0.5, 0.9])
    a = p.parse_args()
    names = a.names or sorted(f.name.replace(".W.npz", "") for f in Path(a.subnets).glob("*.W.npz"))
    rows = []
    for name in names:
        s = Subnet.load(Path(a.subnets) / name)
        groups = cell_groups(s)
        for w in a.wirings:
            for seed in a.seeds if w != "connectome" else [0]:
                rows.append(dict(subnet=s.name, wiring=w, seed=seed,
                                 **stats(make_wiring(w, s.W, seed=seed, groups=groups), s, a.rhos)))
                print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in rows[-1].items()}, flush=True)
            Path(a.out).parent.mkdir(parents=True, exist_ok=True)
            pd.DataFrame(rows).to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
