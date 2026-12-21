"""Analyse experiment 4: spectral-radius vs Frobenius normalisation, wider rho grid, 500/1000/2000-neuron subnets.

  python scripts/analyze_exp4.py results docs/results_exp4
expects results/exp4_{radius,fro}/decoding/<subnet>/s*.csv and, if present, exp5_{radius,fro} (same layout).
Statistics as in analyze_results.py: seed-average per subject, paired Wilcoxon over subjects (connectome minus
each null), Holm-corrected within norm x subnet.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

root, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
frames = []
for norm in ["radius", "fro"]:
    for f in sorted(root.glob(f"exp[45]_{norm}/decoding/*/*.csv")):  # exp5 adds the reciprocity-preserving null
        frames.append(pd.read_csv(f).assign(norm=norm))
dec = pd.concat(frames, ignore_index=True)
dec = dec[dec.model == "reservoir"]
dec["region"] = dec.subnet.str.rsplit("_", n=1).str[0]
dec["size"] = dec.subnet.str.rsplit("_", n=1).str[1].astype(int)
dec["eff_radius"] = dec.rho * dec.unit_radius  # true spectral radius of the scaled matrix
NULLS = [w for w in ["reciprocity_preserving", "degree_preserving", "shuffled_weights", "erdos_renyi"]
         if w in set(dec.wiring)]
WIRINGS = ["connectome"] + NULLS + ["no_recurrence"]
REGIONS = [r for r in ["sensorimotor", "mushroom_body", "central_complex"] if r in set(dec.region)]
COLORS = {"connectome": "#c2410c", "reciprocity_preserving": "#16a34a", "degree_preserving": "#2563eb", "shuffled_weights": "#7c3aed",
          "erdos_renyi": "#0891b2", "no_recurrence": "#9ca3af"}


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1, run)
    return adj


clean = dec[dec.corruption == "clean"]
lines = ["# Experiment 4\n", f"{clean.subject.nunique()} subjects, {clean.seed.nunique()} seeds, "
         f"rho grid max {clean.rho_grid_max.max()}.\n", "## Clean test accuracy (mean over subjects x seeds)\n"]
lines.append(clean.pivot_table(index=["norm", "wiring"], columns="subnet", values="acc").round(3).to_markdown())

stats = []
for (norm, sn), d in clean.groupby(["norm", "subnet"]):
    t = d.groupby(["subject", "wiring"]).acc.mean().unstack()
    rows = []
    for w in NULLS:
        if w not in t or "connectome" not in t:
            continue
        diff = (t["connectome"] - t[w]).dropna()
        p = wilcoxon(diff).pvalue if len(diff) > 1 and (diff != 0).any() else 1.0
        rows.append(dict(norm=norm, subnet=sn, null=w, mean_diff=diff.mean(), wins=int((diff > 0).sum()),
                         n=len(diff), p=p))
    for r, a in zip(rows, holm(np.array([r["p"] for r in rows]))):
        r["p_holm"] = a
    stats += rows
stats = pd.DataFrame(stats)
stats.to_csv(out / "paired_stats.csv", index=False)
lines.append("\n## Connectome minus null, clean accuracy (paired over subjects, Holm within norm x subnet)\n")
lines.append(stats.round(4).to_markdown(index=False))

# does the gap shrink when gain is matched?
gap = stats.pivot_table(index=["subnet", "null"], columns="norm", values="mean_diff")
if {"radius", "fro"} <= set(gap.columns):
    gap["fro_minus_radius"] = gap["fro"] - gap["radius"]
lines.append("\n## Gap (connectome - null) under each normalisation\n")
lines.append(gap.round(4).to_markdown())

# grid edges and effective radius
rmin, rmax = clean.rho.min(), clean.rho_grid_max.max()
edge = clean.groupby(["norm", "subnet", "wiring"]).rho.agg(
    at_top=lambda r: float((r >= rmax).mean()), at_bottom=lambda r: float((r <= rmin).mean()))
lines.append(f"\n## Fraction of runs choosing the grid edge (rho={rmin} or {rmax})\n")
lines.append(edge.round(2).to_markdown())
lines.append("\n## Chosen rho and effective spectral radius (rho x unit_radius), median\n")
lines.append(clean.groupby(["norm", "subnet", "wiring"])[["rho", "unit_radius", "eff_radius", "wiring_cost"]]
             .median().round(2).to_markdown())

# figure: accuracy vs size, per region, both norms
fig, axes = plt.subplots(2, len(REGIONS), figsize=(4.3 * len(REGIONS), 7), sharey=True, squeeze=False)
for i, norm in enumerate(["radius", "fro"]):
    for j, reg in enumerate(REGIONS):
        ax = axes[i, j]
        d = clean[(clean.norm == norm) & (clean.region == reg)]
        for w in WIRINGS:
            g = d[d.wiring == w].groupby(["size", "subject"]).acc.mean().groupby("size")
            if not len(g):
                continue
            m, se = g.mean(), g.std() / np.sqrt(g.count())
            ax.errorbar(m.index, m.values, yerr=se.values, marker="o", capsize=2, color=COLORS[w],
                        lw=2.2 if w == "connectome" else 1.3, label=w)
        ax.axhline(0.25, color="k", lw=0.6, ls=":")
        ax.set_xscale("log"); ax.minorticks_off(); ax.set_xticks([500, 1000, 2000], ["500", "1000", "2000"])
        ax.set_title(f"{reg}, norm={norm}", fontsize=10)
        if i == 1:
            ax.set_xlabel("subnet size (neurons)")
    axes[i, 0].set_ylabel("clean test accuracy")
axes[0, -1].legend(fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(out / "size_curves.png", dpi=150); plt.close(fig)
(out / "summary.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
