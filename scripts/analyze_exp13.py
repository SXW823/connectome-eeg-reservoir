"""Experiment 13: do the claims survive disjoint input/readout neurons (A, B) and excitatory glutamate (C)?  Protocol: docs/exp13_protocol.md.

  python scripts/analyze_exp13.py --bci results/exp13 --hgd results/exp13_hgd --out docs/results_exp13

Do not change the tests or the decision rule below after the runs have started.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from analyze_exp11 import C, DP, HS, SH, SHAM, load
from analyze_exp8 import boot, holm

DIO = [f"central_complex_dio_{n}" for n in (500, 1000, 2000)]
GCX = [f"central_complex_gluexc_{n}" for n in (500, 1000, 2000)]
GSM = [f"sensorimotor_gluexc_{n}" for n in (500, 1000)]
ALPHA = 0.05


def verdict(a, b):
    """a, b: (diff, Holm p) of shuffled weights - connectome without overlap on BCI IV 2a and High-Gamma."""
    ok = [d > 0 and p < ALPHA for d, p in (a, b)]
    return "SURVIVES" if all(ok) else "UNCLEAR (one data set only)" if any(ok) else "DOES NOT SURVIVE"


def table(files, n_sub):
    res, _ = load(files)
    res = res.drop_duplicates(["subnet", "subject", "seed", "wiring"])
    size = res.groupby(["subnet", "wiring"]).size()
    assert (size == 5 * n_sub).all(), f"incomplete runs:\n{size[size != 5 * n_sub]}"
    return res.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bci", default="results/exp13")
    p.add_argument("--hgd", default="results/exp13_hgd")
    p.add_argument("--exp7", default="bluebear_results_exp7")
    p.add_argument("--out", default="docs/results_exp13")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    f = lambda root, nets: [x for n in nets for x in sorted(Path(root).glob(f"decoding/{n}/s*.csv"))]
    T = {"BCI IV 2a": table(f(a.exp7, DIO) + f(a.bci, DIO), 9), "High-Gamma": table(f(a.hgd, DIO), 14)}
    G = table(f(a.bci, GCX + GSM), 9)
    rng = np.random.default_rng(0)

    def test(t, units, w, ref):
        x = t.loc[units].groupby("subject").mean()
        v = (x[w] - x[ref]).values
        lo, hi = boot(v, rng)
        return dict(contrast=f"{w} - {ref}", diff=v.mean(), ci_lo=lo, ci_hi=hi, wins=int((v > 0).sum()), n=len(v),
                    p=wilcoxon(np.round(v, 9)).pvalue if (v != 0).any() else 1.0)

    prim = pd.DataFrame([dict(test=k, data=d, **test(T[d], DIO, SH, C)) for k, d in (("O1", "BCI IV 2a"), ("O2", "High-Gamma"))])
    prim["p_holm"] = holm(prim.p.values)
    v = verdict(*[tuple(r) for r in prim[["diff", "p_holm"]].values])
    sec = pd.DataFrame([dict(data=d, units=u if isinstance(u, str) else "all sizes", **test(t, [u] if isinstance(u, str) else u, w, r))
                        for d, t in T.items() for w, r in ((DP, C), (SH, C), (SH, HS), (HS, C)) for u in [DIO, *DIO]])
    glu = pd.DataFrame([dict(region=n, **test(G, u, w, r)) for n, u, w, r in
                        [("SM", GSM, DP, C), ("SM", GSM, HS, SHAM), ("SM", GSM, HS, C), ("CX", GCX, DP, C), ("CX", GCX, SH, C)]])
    share = {}
    for name, t, units, w in [("BCI IV 2a, no overlap", T["BCI IV 2a"], DIO, SH), ("High-Gamma, no overlap", T["High-Gamma"], DIO, SH),
                              ("glutamate excitatory, SM shorter paths", G, GSM, HS), ("glutamate excitatory, CX weights shuffled", G, GCX, SH)]:
        x = t.loc[units].groupby("subject").mean()
        num, den = (x[w] - x[C]).values, (x[DP] - x[C]).values
        i = rng.integers(0, len(num), (5000, len(num)))
        share[name] = (num.mean() / den.mean(), *np.percentile(num[i].mean(1) / den[i].mean(1), [2.5, 97.5]))
    md = lambda df: df.round(4).to_markdown(index=False)
    acc = pd.concat([*T.values(), G], keys=[*T, "BCI IV 2a, glutamate excitatory"]).groupby(level=[0, 1]).mean()
    lines = ["# Experiment 13: disjoint input and readout, and the sign of glutamate\n",
             f"* **Weight placement on the central complex without input/readout overlap: {v}**\n",
             "## Primary: shuffled weights - connectome, disjoint input/readout (two-sided Wilcoxon, Holm over two)\n", md(prim), "",
             "## Secondary, disjoint input/readout (uncorrected)\n", md(sec), "",
             "## Glutamate excitatory, BCI IV 2a (uncorrected)\n", md(glu), "",
             "## Share of the gap closed (ratio of means, 95% bootstrap CI)\n",
             *[f"* {k}: {100 * s[0]:.0f}% ({100 * s[1]:.0f} to {100 * s[2]:.0f}%)" for k, s in share.items()], "",
             "## Accuracy\n", acc.round(3).to_markdown(), ""]
    (out / "summary.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
