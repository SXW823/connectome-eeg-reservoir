"""Exploratory follow-up to experiment 11, written AFTER the verdict was known: is the new data set at floor?

  python scripts/exp11_floor.py --out docs/results_exp11

It does not change the verdict of scripts/analyze_exp11.py. Subjects are ranked by two scores that do not favour any wiring: the CSP+LDA
test accuracy, and the reservoirs' cross-validation accuracy on the training session averaged over all wirings.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binom, spearmanr, wilcoxon

from analyze_exp11 import CX, GAPS, PRIMARY, SM, load


def table(roots):
    res, lda = load([f for r in roots for n in SM + CX for f in sorted(Path(r).glob(f"decoding/{n}/s*.csv"))])
    res = res.drop_duplicates(["subnet", "subject", "seed", "wiring"])
    t = res.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()
    x = pd.DataFrame({n: t.loc[u].groupby("subject").mean().eval(f"{w} - {r}") for n, u, w, r in GAPS + [p[:4] for p in PRIMARY]})
    x["csp_lda"] = lda.groupby("subject").acc.mean()
    x["train_cv"] = res.groupby("subject").grid_cv_mean.mean()
    x["best_cv"] = res.groupby("subject").grid_cv_best.mean()
    x["dp_sm"] = t.loc[SM]["degree_preserving"].groupby("subject").mean()
    return x


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="docs/results_exp11")
    a = p.parse_args()
    new = table(["bluebear_results_exp11"])
    old = table(["bluebear_results_exp4/exp4_fro", "bluebear_results_exp9", "bluebear_results_exp10"])
    tests = [g[0] for g in GAPS] + [q[0] for q in PRIMARY]
    thr = (binom.ppf(0.95, 240, 0.25) + 1) / 240
    lines = ["# Experiment 11, exploratory: floor effect\n", "Written after the verdict was known; it does not change it.\n",
             f"Accuracy needed to beat chance for one subject (240 trials, one-sided 5%): {thr:.3f}.\n",
             f"* CSP+LDA above it: {(new.csp_lda >= thr).sum()} of {len(new)} subjects",
             f"* Random graph, sensorimotor 500+1000: mean {new.dp_sm.mean():.3f} here, {old.dp_sm.mean():.3f} on BCI IV 2a",
             f"* Best cross-validated accuracy inside the training session, mean over wirings: {new.best_cv.mean():.3f} here, {old.best_cv.mean():.3f} on BCI IV 2a\n",
             "## Spearman correlation of each difference with decodability (n = 20)\n",
             pd.DataFrame([{"test": k, **{f"{s} {q}": v for s in ("csp_lda", "train_cv") for q, v in zip(("rho", "p"), spearmanr(new[k], new[s]))}}
                           for k in tests]).round(3).to_markdown(index=False), "",
             "## Differences in points by group\n"]
    rows = []
    for s in ("csp_lda", "train_cv"):
        top = new[s].rank(ascending=False) <= 10
        groups = [(f"{s}: top 10", new[top]), (f"{s}: bottom 10", new[~top])]
        if s == "csp_lda":
            groups += [("csp_lda above chance", new[new.csp_lda >= thr]), ("csp_lda not above chance", new[new.csp_lda < thr])]
        for name, d in groups:
            rows.append(dict(group=name, n=len(d), **{k: f"{100 * d[k].mean():+.1f} ({(d[k] > 0).sum()}, p {wilcoxon(d[k]).pvalue:.3f})" for k in tests}))
    rows.append(dict(group="BCI IV 2a", n=len(old), **{k: f"{100 * old[k].mean():+.1f} ({(old[k] > 0).sum()}, p {wilcoxon(old[k]).pvalue:.3f})" for k in tests}))
    lines += ["mean (subjects with a positive difference, uncorrected p)\n", pd.DataFrame(rows).to_markdown(index=False), "", "## Subjects\n",
              new.sort_values("csp_lda", ascending=False).round(3).reset_index().to_markdown(index=False), ""]
    (Path(a.out) / "exploratory_floor.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
