"""Collect the hyperparameters chosen by full-data tuning in experiments 4 and 5 (one row per subject x seed x
subnet x wiring) into configs/exp6_tuned_<norm>.csv. run_fewshot.py and run_loso.py borrow from this table:
each target subject gets the most common choice of the other eight subjects.

  python scripts/make_exp6_configs.py bluebear_results_exp4 --norm fro
expects <root>/exp{4,5}_<norm>/decoding/<subnet>/s*.csv (branch claude/project-thread-jvr4c2).
"""
import argparse
from pathlib import Path

import pandas as pd

p = argparse.ArgumentParser()
p.add_argument("root")
p.add_argument("--norm", default="fro")
p.add_argument("--out", default=None)
a = p.parse_args()
files = sorted(Path(a.root).glob(f"exp[45]_{a.norm}/decoding/*/s*.csv"))
if not files:
    raise SystemExit(f"no result CSVs under {a.root}/exp[45]_{a.norm}/decoding/")
d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
d = d[(d.model == "reservoir") & (d.corruption == "clean")]
cols = ["subject", "seed", "subnet", "wiring", "rho", "leak", "input_scale", "grid_cv_best", "acc"]
d = d[cols].rename(columns={"acc": "full_data_acc"}).sort_values(cols[:4])
out = Path(a.out or f"configs/exp6_tuned_{a.norm}.csv")
out.parent.mkdir(parents=True, exist_ok=True)
d.to_csv(out, index=False)
print(f"{len(d)} rows from {len(files)} files -> {out}")
print(d.groupby(["subnet", "wiring"]).size().unstack())
