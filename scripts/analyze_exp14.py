"""Experiment 14: the main comparisons with CSP and z-scores refitted inside every tuning fold.  Protocol: docs/exp14_protocol.md.

  python scripts/analyze_exp14.py --runs bluebear_results_exp14 --out docs/results_exp14

Tests, thresholds and verdict rule are those of analyze_exp11.py. Do not change this file after the runs have started.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from analyze_exp11 import ALPHA, C, CX, DP, GAPS, HS, PRIMARY, SH, SHAM, SM, load, verdict
from analyze_exp8 import boot, holm

ROOT = Path(__file__).resolve().parents[1]
SETS = {"bci2a": ("BCI IV 2a", 9, ["bluebear_results_exp4/exp4_fro", "bluebear_results_exp9", "bluebear_results_exp10"]),
        "zhou2020": ("Zhou et al.", 20, ["bluebear_results_exp11"]), "highgamma": ("High-Gamma", 14, ["bluebear_results_exp12"])}
WIRINGS = {**{n: {C, DP, SH, HS, SHAM} for n in SM}, **{n: {C, DP, SH, HS} for n in CX}}


def table(roots, n_sub):
    res, _ = load([f for r in roots for n in SM + CX for f in sorted(Path(r).glob(f"decoding/{n}/s*.csv"))])
    res = res[[w in WIRINGS[n] for n, w in zip(res.subnet, res.wiring)]].drop_duplicates(["subnet", "subject", "seed", "wiring"])
    size = res.groupby(["subnet", "wiring"]).size()
    assert len(size) == sum(map(len, WIRINGS.values())) and (size == 5 * n_sub).all(), f"incomplete runs:\n{size[size != 5 * n_sub]}"
    return res.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()


def diffs(t, units, w, ref):
    x = t.loc[units].groupby("subject").mean()
    return np.round((x[w] - x[ref]).values, 9)


def row(v, rng):
    lo, hi = boot(v, rng)
    return dict(diff=v.mean(), ci_lo=lo, ci_hi=hi, wins=int((v > 0).sum()), n=len(v), p=wilcoxon(v).pvalue if (v != 0).any() else 1.0)


def evaluate(t, rng):
    gaps = pd.DataFrame([dict(test=n, contrast=f"{w} - {r}", **row(diffs(t, u, w, r), rng)) for n, u, w, r in GAPS])
    prim = pd.DataFrame([dict(test=n, contrast=f"{w} - {r}", **row(diffs(t, u, w, r), rng)) for n, u, w, r, _ in PRIMARY])
    prim["p_holm"] = holm(prim.p.values)
    P, G = prim.set_index("test"), gaps.set_index("test")
    v = [verdict(G.loc[g, "diff"] > 0 and G.loc[g, "p"] < ALPHA, [(P.loc[q, "diff"], P.loc[q, "p_holm"]) for q in qs])
         for g, qs in (("G_SM", ("P1", "P3")), ("G_CX", ("P2", "P4")))]
    return pd.concat([gaps, prim]), v


def share(t, units, w, rng):
    num, den = diffs(t, units, w, C), diffs(t, units, DP, C)
    i = rng.integers(0, len(num), (5000, len(num)))
    lo, hi = np.percentile(num[i].mean(1) / den[i].mean(1), [2.5, 97.5])
    return f"{100 * num.mean() / den.mean():.0f}% ({100 * lo:.0f} to {100 * hi:.0f}%)"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runs", default="results/exp14")
    p.add_argument("--out", default="docs/results_exp14")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)
    new = {k: table([Path(a.runs) / k], n) for k, (_, n, _) in SETS.items()}  # stops here if anything is missing
    old = {k: table([ROOT / r for r in roots], n) for k, (_, n, roots) in SETS.items()}
    md = lambda d: d.round(4).to_markdown(index=False)
    lines, positive = [], {"SM": [], "CX": []}
    for k, (name, n, _) in SETS.items():
        (res, v), (_, v_old) = evaluate(new[k], rng), evaluate(old[k], rng)
        for r, x in zip(("SM", "CX"), v):
            positive[r].append(x == "REPLICATED")
        change = pd.DataFrame([dict(test=q[0], earlier=diffs(old[k], *q[1:4]).mean(), refitted=diffs(new[k], *q[1:4]).mean(),
                                    **{f"change_{c}": x for c, x in row(diffs(new[k], *q[1:4]) - diffs(old[k], *q[1:4]), rng).items()})
                               for q in GAPS + PRIMARY])
        lines += [f"## {name} ({n} subjects)\n", f"* Sensorimotor, path length: **{v[0]}** (earlier tuning: {v_old[0]})",
                  f"* Central complex, weight placement: **{v[1]}** (earlier tuning: {v_old[1]})",
                  f"* Share of the gap closed: sensorimotor, shorter paths {share(new[k], SM, HS, rng)}; central complex, shuffled weights "
                  f"{share(new[k], CX, SH, rng)}\n", md(res), "", "Change against the earlier tuning (uncorrected)\n", md(change), "",
                  "Single sizes, refitted (uncorrected)\n",
                  md(pd.DataFrame([dict(subnet=u, contrast=f"{w} - {r}", **row(diffs(new[k], [u], w, r), rng))
                                   for q in GAPS + PRIMARY for u in q[1] for w, r in [q[2:4]]])), "",
                  "Accuracy, refitted\n", new[k].groupby("subnet").mean().round(3).to_markdown(), ""]
    status = {r: {2: "KEPT", 1: "UNCLEAR", 0: "WITHDRAWN"}[x[0] + x[2]] for r, x in positive.items()}  # BCI IV 2a and High-Gamma
    head = ["# Experiment 14: main comparisons with CSP refitted inside every tuning fold\n", "Verdict words as in experiments 11 and 12; on BCI IV 2a, where the "
            "claims were found, REPLICATED only means that both tests pass.\n", f"* **Sensorimotor, path length: {status['SM']}**",
            f"* **Central complex, weight placement: {status['CX']}**\n"]
    (out / "summary.md").write_text("\n".join(head + lines))
    print("\n".join(head + lines))


if __name__ == "__main__":
    main()
