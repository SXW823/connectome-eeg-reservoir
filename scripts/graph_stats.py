"""Graph statistics per subnet and wiring: reciprocity and input-to-output path length.

  python scripts/graph_stats.py data/subnets docs/results_exp4/graph_stats.csv --seeds 0 1 2
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse.csgraph import shortest_path

from flyres.connectome import Subnet
from flyres.nulls import make_wiring

p = argparse.ArgumentParser()
p.add_argument("subnets")
p.add_argument("out")
p.add_argument("--seeds", type=int, nargs="+", default=[0])
p.add_argument("--wirings", nargs="+", default=["connectome", "reciprocity_preserving", "degree_preserving",
                                                "shuffled_weights", "erdos_renyi"])
a = p.parse_args()
rows = []
for f in sorted(Path(a.subnets).glob("*.W.npz")):
    s = Subnet.load(Path(a.subnets) / f.name.replace(".W.npz", ""))
    for w in a.wirings:
        for seed in a.seeds if w != "connectome" else [0]:
            B = (make_wiring(w, s.W, seed=seed) != 0).astype(float)
            # W[i, j] is j -> i; csgraph walks row -> col, so use the transpose
            D = shortest_path(B.T.tocsr(), indices=s.input_idx, unweighted=True)[:, s.output_idx]
            fin = np.isfinite(D)
            rows.append(dict(subnet=s.name, wiring=w, seed=seed, reciprocity=float(B.multiply(B.T).sum() / B.sum()),
                             hops_in_out=float(D[fin].mean()), reach_in_out=float(fin.mean())))
            print(rows[-1], flush=True)
df = pd.DataFrame(rows)
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
df.to_csv(a.out, index=False)
print(df.groupby(["subnet", "wiring"])[["reciprocity", "hops_in_out", "reach_in_out"]].mean().round(3).to_string())
