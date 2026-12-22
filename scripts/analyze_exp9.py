"""Analyse experiment 9 (is input -> readout path length the cause of the deficit?).

  python scripts/analyze_exp9.py --exp9 results/exp9 --out docs/results_exp9

connectome and degree_preserving come from exp4. Contrasts fixed before the full run, paired Wilcoxon over subjects (seed
means), Holm-corrected over the units of one contrast and level. If path length is the cause on the sensorimotor subnets:
  short_vs_sham   hops_short - hops_short_sham    > 0: moving 4% of the edges helps only if it shortens the paths
  fixed_vs_free   hops_fixed - hops_free          < 0: the same number of moved edges helps less if the paths stay long
  fixed           hops_fixed - connectome         ~ 0: rewiring without shortening does not help
  short           hops_short - connectome         close to the gap
  short_vs_all    hops_short - degree_preserving  ~ 0
On the central complex the paths are already short (2.4 hops), so path length should explain little there.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from analyze_exp8 import boot, holm, load

CONTRASTS = [("gap", "degree_preserving", "connectome"), ("short_vs_sham", "hops_short", "hops_short_sham"),
             ("fixed_vs_free", "hops_fixed", "hops_free"), ("fixed", "hops_fixed", "connectome"),
             ("fixed_q4", "hops_fixed_q4", "connectome"), ("short", "hops_short", "connectome"),
             ("short_sham", "hops_short_sham", "connectome"), ("free", "hops_free", "connectome"),
             ("short_vs_all", "hops_short", "degree_preserving")]
ORDER = ["connectome", "hops_short_sham", "hops_fixed", "hops_fixed_q4", "hops_short", "hops_free", "degree_preserving"]
LABEL = {"connectome": "connectome", "hops_short_sham": "4% moved, same length", "hops_fixed": "many moved, same length",
         "hops_fixed_q4": "more moved, nearly same length", "hops_short": "4% moved, paths shortened",
         "hops_free": "many moved, length free", "degree_preserving": "all rewired"}
REGIONS = {"sensorimotor": "Sensorimotor", "central_complex": "Central complex"}
LONG, SHORT, REF = "#6b7280", "#c2410c", "#111827"
COLOR = {"connectome": REF, "degree_preserving": REF, "hops_short": SHORT, "hops_free": SHORT}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp9", default="results/exp9")
    p.add_argument("--exp4", default="bluebear_results_exp4/exp4_fro")
    p.add_argument("--exp7", default="bluebear_results_exp7")
    p.add_argument("--graph", default="docs/results_exp9/hop_graph_stats.csv")
    p.add_argument("--out", default="docs/results_exp9")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    new = load(sorted(Path(a.exp9).glob("decoding/*/*.csv")))
    subnets = sorted(new.subnet.unique())
    key = ["subnet", "subject", "seed"]
    old = load([f for sn in subnets for f in sorted(Path(a.exp4).glob(f"decoding/{sn}/*.csv"))])
    old = old[old.wiring.isin(["connectome", "degree_preserving"])].merge(new[key].drop_duplicates(), on=key)
    d = pd.concat([new[~new.wiring.isin(["connectome", "degree_preserving"])], old], ignore_index=True)
    t = d.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()
    region = [s.rsplit("_", 1)[0] for s in t.index.get_level_values(0)]
    pooled = t.assign(region=region).groupby(["region", "subject"]).mean()
    rng = np.random.default_rng(0)
    rows = []
    for level, tab in [("region mean", pooled), ("subnet", t)]:
        for unit, x in tab.groupby(level=0):
            for name, w, ref in CONTRASTS:
                if w not in x or ref not in x:
                    continue
                v = (x[w] - x[ref]).dropna().values
                if len(v) < 2:
                    continue
                lo, hi = boot(v, rng)
                rows.append(dict(level=level, unit=unit, contrast=name, wiring=w, reference=ref, diff=v.mean(), ci_lo=lo, ci_hi=hi,
                                 wins=int((v > 0).sum()), n=len(v), p=wilcoxon(v).pvalue if (v != 0).any() else 1.0))
    lines = ["# Experiment 9: is input -> readout path length the cause of the deficit?\n", "## Clean accuracy\n",
             d.pivot_table(index="subnet", columns="wiring", values="acc").reindex(columns=ORDER).round(3).to_markdown(), ""]
    if rows:
        st = pd.DataFrame(rows)
        st["p_holm"] = np.nan
        for _, idx in st.groupby(["level", "contrast"]).groups.items():
            st.loc[idx, "p_holm"] = holm(st.loc[idx, "p"].values)
        gap = st[st.contrast == "gap"].set_index("unit")["diff"]
        st["gap_closed"] = [r["diff"] / gap[r["unit"]] if r["reference"] == "connectome" else np.nan for _, r in st.iterrows()]
        st.to_csv(out / "paired_stats.csv", index=False)
        lines += ["## Paired contrasts\n", st.sort_values(["level", "contrast", "unit"]).round(4).to_markdown(index=False), ""]
    files = sorted(Path(a.exp9).glob("dynamics/*/*.csv"))
    if files:
        ref = [f for sn in subnets for f in sorted(Path(a.exp7).glob(f"dynamics/{sn}/*.csv"))]
        dyn = pd.concat([pd.read_csv(f) for f in files + ref], ignore_index=True)
        dyn = dyn[dyn.wiring.isin(ORDER)]
        m = dyn.groupby(["subnet", "wiring"])[["rho", "eff_radius", "active_frac", "pr_all", "pr_out", "pr_feat", "mc_out"]].mean()
        m.to_csv(out / "dynamics.csv")
        lines += ["## Dynamics at each wiring's tuned hyperparameters\n", m.round(3).to_markdown(), ""]
    g = pd.read_csv(a.graph).groupby(["subnet", "wiring"])[["edges_moved", "hops_in_out", "unit_radius_fro"]].mean()
    lines += ["## Edges moved and path length\n", g.round(3).to_markdown(), ""]
    plot(d, g, out)
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def plot(d, g, out):
    """Accuracy against input -> readout path length, one panel per region and size."""
    acc = d.groupby(["subnet", "wiring"]).acc.mean()
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 6.4), sharey="row", sharex="row")
    mk = {"connectome": "s", "degree_preserving": "D", "hops_short_sham": "o", "hops_short": "o", "hops_fixed": "^",
          "hops_free": "^", "hops_fixed_q4": "v"}
    for i, (r, title) in enumerate(REGIONS.items()):
        for j, size in enumerate([500, 1000, 2000]):
            ax, sn = axes[i, j], f"{r}_{size}"
            for w in ORDER:
                if (sn, w) in acc.index and (sn, w) in g.index:
                    ax.plot(g.loc[(sn, w), "hops_in_out"], 100 * acc[(sn, w)], mk[w], ms=8, color=COLOR.get(w, LONG),
                            mec="white", mew=.8, label=LABEL[w], ls="none")
            ax.set_title(f"{title}, {size} neurons", fontsize=9, loc="left")
            ax.grid(color="#e5e7eb", lw=.6); ax.set_axisbelow(True)
            for s in ["top", "right"]:
                ax.spines[s].set_visible(False)
        axes[i, 0].set_ylabel("accuracy (%)", fontsize=9)
    fig.supxlabel("mean input to readout path length (synapses)", fontsize=9)
    h, l = max((ax.get_legend_handles_labels() for ax in axes.ravel()), key=lambda x: len(x[0]))
    fig.legend(h, l, loc="upper center", ncol=4, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, .92)); fig.savefig(out / "path_length.png", dpi=170); plt.close(fig)


if __name__ == "__main__":
    main()
