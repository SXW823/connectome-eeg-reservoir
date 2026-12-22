"""Analyse experiment 8 (causal test of the dense core).

  python scripts/analyze_exp8.py --exp8 results/exp8 --out docs/results_exp8

Reads the new wirings from --exp8 and degree_preserving (and the old connectome runs, as a reproducibility check) from
exp4 / exp7. Contrasts fixed before the full run, each a paired Wilcoxon test over subjects (seed means), Holm-corrected over
the subnets of one contrast (sensorimotor, central_complex, central_complex_dio; the mushroom body has no gap to close):
  necessity     core_dissolved - sham_rewired    > 0 if the dense core causes the deficit
  necessity_x5  the same after dissolving five successive cores
  sufficiency   core_kept - degree_preserving    < 0 if the core alone is enough to cause the deficit
  arrangement   core_shuffled - connectome       > 0 if the wiring inside the core matters at constant density
  rest          core_kept - connectome           > 0 if the wiring outside the core causes the deficit
  sham          sham_rewired - connectome        effect of the same number of swaps with the core intact
  removal       core_removed - connectome
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

CONTRASTS = [("necessity", "core_dissolved", "sham_rewired"), ("necessity_x5", "core_dissolved_x5", "sham_rewired_x5"),
             ("sufficiency", "core_kept", "degree_preserving"), ("arrangement", "core_shuffled", "connectome"),
             ("rest", "core_kept", "connectome"), ("sham", "sham_rewired", "connectome"),
             ("sham_x5", "sham_rewired_x5", "connectome"), ("removal", "core_removed", "connectome"),
             ("gap", "degree_preserving", "connectome"), ("dissolved", "core_dissolved", "connectome"),
             ("dissolved_x5", "core_dissolved_x5", "connectome")]
ORDER = ["connectome", "sham_rewired", "sham_rewired_x5", "core_shuffled", "core_removed", "core_dissolved",
         "core_dissolved_x5", "core_kept", "degree_preserving"]
LABEL = {"connectome": "connectome", "sham_rewired": "sham (core intact)", "sham_rewired_x5": "sham, 5-core dose",
         "core_shuffled": "core shuffled inside", "core_removed": "core deleted", "core_dissolved": "core dissolved",
         "core_dissolved_x5": "5 cores dissolved", "core_kept": "core kept, rest rewired",
         "degree_preserving": "all rewired"}
REGIONS = {"sensorimotor": "Sensorimotor", "central_complex": "Central complex",
           "central_complex_dio": "Central complex, separate input/readout", "mushroom_body": "Mushroom body (control)"}


def holm(ps):
    ps = np.asarray(ps, float); order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1, run)
    return adj


def load(files):
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    d = d[(d.model == "reservoir") & (d.corruption == "clean")]
    return d[["subnet", "subject", "seed", "wiring", "acc"]]


def boot(diff, rng, n=5000):
    m = diff[rng.integers(0, len(diff), (n, len(diff)))].mean(1)
    return np.percentile(m, [2.5, 97.5])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp8", default="results/exp8")
    p.add_argument("--exp4", default="bluebear_results_exp4/exp4_fro")
    p.add_argument("--exp7", default="bluebear_results_exp7")
    p.add_argument("--graph", default="docs/results_exp8/core_graph_stats.csv")
    p.add_argument("--out", default="docs/results_exp8")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    new = load(sorted(Path(a.exp8).glob("decoding/*/*.csv")))
    subnets = sorted(new.subnet.unique())
    old = load([f for r in (a.exp4, a.exp7) for sn in subnets for f in sorted(Path(r).glob(f"decoding/{sn}/*.csv"))])
    key = ["subnet", "subject", "seed"]
    chk = new[new.wiring == "connectome"].merge(old[old.wiring == "connectome"], on=key, suffixes=("_new", "_old"))
    same = (chk.acc_new - chk.acc_old).abs()
    new = new[new.wiring != "degree_preserving"]
    dp = old[old.wiring == "degree_preserving"].merge(new[key].drop_duplicates(), on=key)
    d = pd.concat([new, dp], ignore_index=True)
    lines = ["# Experiment 8: is the dense core the cause of the connectome's deficit?\n",
             f"Reproducibility: {len(chk)} connectome runs repeated from exp4/exp7, mean |accuracy change| {same.mean():.4f}, "
             f"max {same.max():.4f}, identical {100 * (same == 0).mean():.0f}%.\n",
             "## Clean accuracy (mean over subjects x seeds)\n",
             d.pivot_table(index="subnet", columns="wiring", values="acc").reindex(columns=ORDER).round(3).to_markdown(), ""]
    t = d.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()
    t["region"] = [s.rsplit("_", 1)[0] for s in t.index.get_level_values(0)]
    pooled = t.groupby(["region", "subject"])[[c for c in t if c != "region"]].mean()  # mean over the three sizes
    rng = np.random.default_rng(0)
    rows = []
    for level, tab in [("subnet", t.drop(columns="region")), ("region mean", pooled)]:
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
    st = pd.DataFrame(rows)
    st["p_holm"] = np.nan
    for (_, _), idx in st[~st.unit.str.startswith("mushroom")].groupby(["level", "contrast"]).groups.items():
        st.loc[idx, "p_holm"] = holm(st.loc[idx, "p"].values)
    gap = st[st.contrast == "gap"].set_index(["level", "unit"])["diff"]
    vs = st[st.reference == "connectome"].copy()
    vs["gap_closed"] = [r["diff"] / gap[(r["level"], r["unit"])] if gap.get((r["level"], r["unit"]), 0) > 0.01 else np.nan
                        for _, r in vs.iterrows()]
    st["gap_closed"] = vs["gap_closed"]
    st.to_csv(out / "paired_stats.csv", index=False)
    for level in ["region mean", "subnet"]:
        lines += [f"## Paired contrasts, {level} (accuracy difference; gap_closed = share of the all-rewired minus connectome gap)\n",
                  st[st.level == level].drop(columns="level").sort_values(["contrast", "unit"]).round(4).to_markdown(index=False), ""]
    files = sorted(Path(a.exp8).glob("dynamics/*/*.csv"))
    if files:
        dyn = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
        ref = [pd.read_csv(f) for r in [a.exp7] for sn in subnets for f in sorted(Path(r).glob(f"dynamics/{sn}/*.csv"))]
        if ref:
            ref = pd.concat(ref, ignore_index=True)
            dyn = pd.concat([dyn, ref[ref.wiring == "degree_preserving"]], ignore_index=True)
        cols = ["rho", "eff_radius", "active_frac", "pr_all", "pr_out", "pr_feat", "mc_out", "lead_neff", "top10_neff"]
        m = dyn.groupby(["subnet", "wiring"])[cols].mean()
        m.to_csv(out / "dynamics.csv")
        lines += ["## Dynamics at each wiring's tuned hyperparameters\n", m.round(3).to_markdown(), ""]
    if Path(a.graph).exists():
        g = pd.read_csv(a.graph)
        lines += ["## Graph statistics (core = the connectome's own top-10% set)\n",
                  g.drop(columns="seed").groupby(["subnet", "wiring"], sort=False).mean().round(3).to_markdown(), ""]
    plot(st, out)
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:5]))
    print(st[st.level == "region mean"].drop(columns="level").round(4).to_string(index=False))


def plot(st, out):
    """Accuracy difference to the connectome per wiring; one panel per region, large mark = mean over sizes."""
    regs = [r for r in REGIONS if (st.unit == r).any()]
    fig, axes = plt.subplots(1, len(regs), figsize=(3.3 * len(regs) + 1.6, 4.2), sharex=True, sharey=True, squeeze=False)
    order = [w for w in ORDER if w != "connectome"][::-1]
    col = {"sham_rewired": "#6b7280", "sham_rewired_x5": "#6b7280", "degree_preserving": "#111827", "core_kept": "#c2410c"}
    for ax, r in zip(axes[0], regs):
        v = st[st.reference == "connectome"].drop_duplicates(["unit", "wiring"])
        for y, w in enumerate(order):
            c = col.get(w, "#2563eb")
            for size, dy in [(500, .22), (1000, 0), (2000, -.22)]:
                e = v[(v.unit == f"{r}_{size}") & (v.wiring == w)]
                if len(e):
                    ax.plot(100 * e["diff"], [y + dy], "o", ms=3.5, color=c, alpha=.45, mew=0)
            e = v[(v.unit == r) & (v.wiring == w)]
            if len(e):
                e = e.iloc[0]
                ax.plot([100 * e.ci_lo, 100 * e.ci_hi], [y, y], color=c, lw=2)
                ax.plot(100 * e["diff"], y, "o", ms=8, color=c, mec="white", mew=1)
        ax.axvline(0, color="#111827", lw=.8)
        ax.set_title(REGIONS[r], fontsize=9, loc="left")
        ax.set_yticks(range(len(order)), [LABEL[w] for w in order])
        ax.tick_params(axis="y", length=0); ax.grid(axis="x", color="#e5e7eb", lw=.6); ax.set_axisbelow(True)
        for s in ["top", "right", "left"]:
            ax.spines[s].set_visible(False)
    fig.supxlabel("accuracy minus connectome (points); large = mean over sizes with 95% bootstrap CI, small = 500/1000/2000 neurons",
                  fontsize=8)
    fig.tight_layout(); fig.savefig(out / "core_test.png", dpi=170); plt.close(fig)


if __name__ == "__main__":
    main()
