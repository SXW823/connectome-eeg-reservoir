"""Experiment 11: frozen replication test on a second EEG data set (protocol: docs/exp11_protocol.md).

  python scripts/analyze_exp11.py --runs results/exp11 --out docs/results_exp11
  python scripts/analyze_exp11.py --original --out /tmp/original     # the same code on the BCI IV 2a runs

Do not change the tests, units or thresholds below after the replication runs have started.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from analyze_exp8 import boot, holm

SM, CX = ["sensorimotor_500", "sensorimotor_1000"], ["central_complex_500", "central_complex_1000", "central_complex_2000"]
C, DP, SH, HS, SHAM = "connectome", "degree_preserving", "shuffled_weights", "hops_short", "hops_short_sham"
GAPS = [("G_SM", SM, DP, C), ("G_CX", CX, DP, C)]
PRIMARY = [("P1", SM, HS, SHAM, "sensorimotor: shorter paths beat the 4% control"),
           ("P2", CX, SH, C, "central complex: shuffled weights beat the connectome"),
           ("P3", SM, HS, SH, "sensorimotor: shorter paths beat shuffled weights"),
           ("P4", CX, SH, HS, "central complex: shuffled weights beat shorter paths")]
SECONDARY = [("SM: many moved, same length - length free", SM, "hops_fixed", "hops_free"),
             ("SM: many moved, same length - connectome", SM, "hops_fixed", C),
             ("CX: weights shuffled per source - connectome", CX, "weights_pre", C),
             ("SM 2000: shorter paths - 4% control", ["sensorimotor_2000"], HS, SHAM),
             ("SM 2000: gap", ["sensorimotor_2000"], DP, C)]
ALPHA = 0.05


def load(files):
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    d = d[d.corruption == "clean"]
    return d[d.model == "reservoir"], d[d.model == "csp_lda"]


def verdict(gap_ok, tests):
    """tests: list of (diff, holm p). Every test has to hold in the predicted direction."""
    if not gap_ok:
        return "NOT TESTABLE (the connectome does not lose to the random graph here)"
    ok = [d > 0 and p < ALPHA for d, p in tests]
    return "REPLICATED" if all(ok) else "PARTLY REPLICATED" if ok[0] else "NOT REPLICATED"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runs", default="results/exp11")
    p.add_argument("--original", action="store_true")
    p.add_argument("--out", default="docs/results_exp11")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    nets = SM + ["sensorimotor_2000"] + CX
    roots = ["bluebear_results_exp4/exp4_fro", "bluebear_results_exp9", "bluebear_results_exp10"] if a.original else [a.runs]
    res, lda = load([f for r in roots for n in nets for f in sorted(Path(r).glob(f"decoding/{n}/s*.csv"))])
    res = res.drop_duplicates(["subnet", "subject", "seed", "wiring"])
    t = res.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()
    n_sub = t.index.get_level_values(1).nunique()
    if not a.original:
        assert n_sub == 20 and (res.groupby(["subnet", "wiring"]).size() == 100).all(), "incomplete runs"
    rng = np.random.default_rng(0)

    def test(units, w, ref):
        x = t.loc[units].groupby("subject").mean()
        v = (x[w] - x[ref]).values
        lo, hi = boot(v, rng)
        return dict(diff=v.mean(), ci_lo=lo, ci_hi=hi, wins=int((v > 0).sum()), n=len(v),
                    dz=v.mean() / v.std(ddof=1), p=wilcoxon(v).pvalue if (v != 0).any() else 1.0)

    gaps = pd.DataFrame([dict(test=n, contrast=f"{w} - {r}", **test(u, w, r)) for n, u, w, r in GAPS])
    prim = pd.DataFrame([dict(test=n, prediction=txt, **test(u, w, r)) for n, u, w, r, txt in PRIMARY])
    prim["p_holm"] = holm(prim.p.values)
    sec = pd.DataFrame([dict(contrast=n, **test(u, w, r)) for n, u, w, r in SECONDARY])
    P = prim.set_index("test")
    g = {r.test: r["diff"] > 0 and r.p < ALPHA for _, r in gaps.iterrows()}
    v_sm = verdict(g["G_SM"], [(P.loc[k, "diff"], P.loc[k, "p_holm"]) for k in ("P1", "P3")])
    v_cx = verdict(g["G_CX"], [(P.loc[k, "diff"], P.loc[k, "p_holm"]) for k in ("P2", "P4")])
    share = {}
    for name, units, w in [("SM, shorter paths", SM, HS), ("CX, weights shuffled", CX, SH)]:
        x = t.loc[units].groupby("subject").mean()
        num, den = (x[w] - x[C]).values, (x[DP] - x[C]).values
        i = rng.integers(0, len(num), (5000, len(num)))
        share[name] = (num.mean() / den.mean(), *np.percentile(num[i].mean(1) / den[i].mean(1), [2.5, 97.5]))
    md = lambda df: df.round(4).to_markdown(index=False)
    lines = [f"# Experiment 11: frozen replication ({'original data, BCI IV 2a' if a.original else 'Zhou et al. 2021'}, {n_sub} subjects)\n",
             f"* **Sensorimotor, path length: {v_sm}**", f"* **Central complex, weight placement: {v_cx}**\n",
             "## Precondition: the connectome loses to the random graph\n", md(gaps), "",
             "## Primary tests (two-sided Wilcoxon, Holm over four)\n", md(prim), "",
             "## Share of the gap closed (ratio of means, 95% bootstrap CI)\n",
             *[f"* {k}: {100 * v[0]:.0f}% ({100 * v[1]:.0f} to {100 * v[2]:.0f}%)" for k, v in share.items()], "",
             "## Secondary (not part of the verdict, uncorrected)\n", md(sec), "", "## Accuracy\n",
             res.pivot_table(index="subnet", columns="wiring", values="acc").reindex(nets).round(3).to_markdown(), ""]
    if len(lda):
        b = lda.groupby("subject").acc.mean()
        lines += [f"CSP+LDA: mean {b.mean():.3f}, range {b.min():.3f}-{b.max():.3f} (chance 0.25)\n"]
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    t.to_csv(out / "accuracy_by_subject.csv")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
