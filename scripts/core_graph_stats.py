"""Experiment 8: what each core manipulation does to the graph (no EEG needed).

The core is always the connectome's own top-10% set (nulls.leading_core), so its density is tracked across wirings.

  python scripts/core_graph_stats.py data/subnets docs/results_exp8/core_graph_stats.csv --names sensorimotor_1000
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy.sparse.csgraph import shortest_path

from flyres.connectome import Subnet
from flyres.esn import spectral_radius
from flyres.nulls import leading_core, make_wiring

WIRINGS = ["connectome", "sham_rewired", "core_shuffled", "core_kept", "core_removed", "core_dissolved",
           "sham_rewired_x5", "core_dissolved_x5", "degree_preserving"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("subnets"); p.add_argument("out")
    p.add_argument("--names", nargs="+", required=True)
    p.add_argument("--wirings", nargs="+", default=WIRINGS)
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    a = p.parse_args()
    rows = []
    for name in a.names:
        s = Subnet.load(Path(a.subnets) / name)
        core = leading_core(s.W)
        B0 = sp.csr_matrix(s.W != 0)
        for w in a.wirings:
            for seed in a.seeds if w != "connectome" else [0]:
                W = sp.csr_matrix(make_wiring(w, s.W, seed=seed, io=(s.input_idx, s.output_idx)), dtype=float)
                B = sp.csr_matrix(W != 0).astype(float)
                Bc = B[core][:, core]
                mass = np.sort(np.square(W.data))
                D = shortest_path(B.T.tocsr(), indices=s.input_idx, unweighted=True)[:, s.output_idx]
                rows.append(dict(
                    subnet=name, wiring=w, seed=seed, n_core=int(core.sum()),
                    core_in_input=float(core[s.input_idx].mean()), core_in_output=float(core[s.output_idx].mean()),
                    core_edges=int(Bc.sum()), core_rel_density=float(Bc.mean() / B.mean()),
                    core_reciprocity=float(Bc.multiply(Bc.T).sum() / max(Bc.sum(), 1)),
                    core_weight_share=float((W[core][:, core].data ** 2).sum() / mass.sum()),
                    edges_moved=1 - float(B.multiply(B0).sum() / B0.sum()),
                    unit_radius_fro=spectral_radius(W) / np.sqrt(mass.sum() / s.n),
                    hops_in_out=float(D[np.isfinite(D)].mean()),
                    direct_in_out=float((np.asarray(B[s.output_idx][:, s.input_idx].sum(1)).ravel() > 0).mean())))
        print(pd.DataFrame(rows).query("subnet == @name").drop(columns=["subnet", "seed"]).groupby("wiring", sort=False)
              .mean().round(3).to_string(), flush=True)
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
