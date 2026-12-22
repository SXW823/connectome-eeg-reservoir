"""Experiment 12: second frozen replication, High-Gamma Dataset (protocol: docs/exp12_protocol.md).

  python scripts/analyze_exp12.py --runs bluebear_results_exp12 --out docs/results_exp12

Tests, thresholds and verdict rule are imported unchanged from analyze_exp11.py; new are the decodability gate, fixed before any run in
configs/exp12_gate.csv, and the pooled test over both replications. Do not change this file after the runs have started.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm, wilcoxon

from analyze_exp11 import ALPHA, C, CX, DP, GAPS, HS, PRIMARY, SECONDARY, SH, SM, load, verdict
from analyze_exp8 import boot, holm

MIN_SUBJECTS = 9


def by_subject(root, n_sub):
    nets = SM + ["sensorimotor_2000"] + CX
    res, lda = load([f for n in nets for f in sorted(Path(root).glob(f"decoding/{n}/s*.csv"))])
    assert not res.duplicated(["subnet", "subject", "seed", "wiring"]).any(), "duplicated runs"
    assert res.subject.nunique() == n_sub and (res.groupby(["subnet", "wiring"]).size() == 5 * n_sub).all(), "incomplete runs"
    return res, lda, res.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()


def diffs(t, units, w, ref):
    x = t.loc[units].groupby("subject").mean()
    return (x[w] - x[ref]).values


def row(v, rng):
    lo, hi = boot(v, rng)
    return dict(diff=v.mean(), ci_lo=lo, ci_hi=hi, wins=int((v > 0).sum()), n=len(v), dz=v.mean() / v.std(ddof=1),
                p=wilcoxon(v).pvalue if (v != 0).any() else 1.0)


def stouffer(vs):
    """Two-sided p of the signed Wilcoxon z values of independent data sets, weighted by sqrt(n)."""
    z = [np.sign(v.mean()) * norm.isf(wilcoxon(v).pvalue / 2) for v in vs]
    w = np.sqrt([len(v) for v in vs])
    return float(2 * norm.sf(abs(np.dot(w, z)) / np.sqrt((w ** 2).sum())))


def tables(t, rng):
    gaps = pd.DataFrame([dict(test=n, contrast=f"{w} - {r}", **row(diffs(t, u, w, r), rng)) for n, u, w, r in GAPS])
    prim = pd.DataFrame([dict(test=n, prediction=txt, **row(diffs(t, u, w, r), rng)) for n, u, w, r, txt in PRIMARY])
    prim["p_holm"] = holm(prim.p.values)
    P = prim.set_index("test")
    g = {r.test: r["diff"] > 0 and r.p < ALPHA for _, r in gaps.iterrows()}
    v = [verdict(g[k], [(P.loc[q, "diff"], P.loc[q, "p_holm"]) for q in qs]) for k, qs in (("G_SM", ("P1", "P3")), ("G_CX", ("P2", "P4")))]
    return gaps, prim, v


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runs", default="results/exp12")
    p.add_argument("--gate", default="configs/exp12_gate.csv")
    p.add_argument("--exp11", default="bluebear_results_exp11")
    p.add_argument("--out", default="docs/results_exp12")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)
    gate = pd.read_csv(a.gate).set_index("subject")
    keep = gate.index[gate.included]
    res, lda, t_all = by_subject(a.runs, 14)
    t = t_all[t_all.index.get_level_values("subject").isin(keep)]
    gaps, prim, v = tables(t, rng)
    if len(keep) < MIN_SUBJECTS:
        v = [f"NOT TESTABLE (only {len(keep)} subjects pass the gate)"] * 2
    _, _, t11 = by_subject(a.exp11, 20)
    everyone = tables(t_all, rng)
    sec = pd.DataFrame([dict(contrast=n, **row(diffs(t, u, w, r), rng)) for n, u, w, r in SECONDARY])
    pooled = []
    for n, u, w, r in GAPS + [q[:4] for q in PRIMARY]:
        vs = [diffs(t11, u, w, r), diffs(t, u, w, r)]
        pooled.append(dict(test=n, exp11=vs[0].mean(), exp12=vs[1].mean(), p=stouffer(vs)))
    share = []
    for name, units, w in [("SM, shorter paths", SM, HS), ("CX, weights shuffled", CX, SH)]:
        num, den = diffs(t, units, w, C), diffs(t, units, DP, C)
        i = rng.integers(0, len(num), (5000, len(num)))
        lo, hi = np.percentile(num[i].mean(1) / den[i].mean(1), [2.5, 97.5])
        share.append(f"* {name}: {100 * num.mean() / den.mean():.0f}% ({100 * lo:.0f} to {100 * hi:.0f}%)")
    md = lambda d: d.round(4).to_markdown(index=False)
    acc = res[res.subject.isin(keep)].pivot_table(index="subnet", columns="wiring", values="acc")
    lines = [f"# Experiment 12: second frozen replication (High-Gamma Dataset, {len(keep)} of 14 subjects pass the gate)\n",
             f"* **Sensorimotor, path length: {v[0]}**", f"* **Central complex, weight placement: {v[1]}**\n",
             "## Precondition\n", md(gaps), "", "## Primary tests (two-sided Wilcoxon, Holm over four)\n", md(prim), "",
             "## Share of the gap closed (ratio of means, 95% bootstrap CI)\n", *share, "",
             "## Pooled over both replications (Stouffer, weights sqrt(n), uncorrected, not part of the verdict)\n", md(pd.DataFrame(pooled)), "",
             "## Secondary (not part of the verdict, uncorrected)\n", md(sec), "",
             f"## All 14 subjects, without the gate (sensorimotor: {everyone[2][0]}; central complex: {everyone[2][1]})\n",
             md(everyone[0]), "", md(everyone[1]), "", "## Accuracy, subjects that pass the gate\n", acc.round(3).to_markdown(), "",
             "## Gate\n", gate.assign(csp_lda_test=lda.groupby("subject").acc.mean()).round(3).reset_index().to_markdown(index=False), ""]
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    t_all.to_csv(out / "accuracy_by_subject.csv")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
