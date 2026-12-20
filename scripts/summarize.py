"""Summarise run_decoding CSVs: mean accuracy per model/wiring and corruption, and paired differences vs. the
connectome wiring (Wilcoxon signed-rank over subject x seed pairs)."""
import argparse
import glob

import pandas as pd
from scipy.stats import wilcoxon

p = argparse.ArgumentParser()
p.add_argument("csvs", nargs="+")
a = p.parse_args()
d = pd.concat([pd.read_csv(f) for g in a.csvs for f in glob.glob(g)], ignore_index=True)
d["name"] = d.model.where(d.model != "reservoir", "res:" + d.wiring.astype(str))
tab = d.pivot_table(index="name", columns="corruption", values="acc", aggfunc="mean")
print(tab.round(3).to_string())
res = d[d.model == "reservoir"].pivot_table(index=["subject", "seed", "corruption"], columns="wiring", values="acc")
print("\nconnectome minus each null (mean, Wilcoxon p), clean test set:")
clean = res.xs("clean", level="corruption")
for w in clean.columns:
    if w == "connectome":
        continue
    diff = clean["connectome"] - clean[w]
    pval = wilcoxon(diff).pvalue if (diff != 0).any() and len(diff) > 5 else float("nan")
    print(f"  {w:18s} {diff.mean():+.3f}  p={pval:.3g}  n={len(diff)}")
if "grid_cv_std" in d:
    print("\nH3 hyperparameter sensitivity (std of inner-CV accuracy over the grid):")
    print(d[(d.model == "reservoir") & (d.corruption == "clean")].groupby("wiring")[["grid_cv_std", "wiring_cost"]].mean().round(3).to_string())
