"""Analyse experiment 10 (what is left of the gap after path length: weight placement or direct synapses?).

  python scripts/analyze_exp10.py --exp10 results/exp10 --out docs/results_exp10

connectome, degree_preserving and shuffled_weights come from exp4, hops_short from exp9. Contrasts fixed before the run, paired
Wilcoxon over subjects (seed means), Holm-corrected over the units of one contrast and level:
  shuffled, pre, post, flat   weight manipulation - connectome, same edges. > 0 if the placement of the weights costs accuracy;
                              pre keeps each neuron's total output strength, post its total input strength
  flat_gap                    degree_preserving_flat - flat: the gap that topology alone makes when all weights are equal
  gap_change                  (degree_preserving - connectome) - flat_gap: > 0 if equal weights shrink the gap
  direct                      direct_short - connectome (4% of the edges become direct input -> readout synapses)
  direct_vs_all               direct_short - degree_preserving: ~ 0 if short and direct paths are all that is missing
  short_shuffled_vs_short     hops_short_shuffled - hops_short: do weight placement and path length add up?
  short_shuffled_vs_all       hops_short_shuffled - degree_preserving: ~ 0 if both together explain the gap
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

C, DP = "connectome", "degree_preserving"
CONTRASTS = [("gap", DP, C), ("shuffled", "shuffled_weights", C), ("pre", "weights_pre", C), ("post", "weights_post", C),
             ("flat", "flat", C), ("flat_gap", "degree_preserving_flat", "flat"), ("direct", "direct_short", C),
             ("direct_vs_all", "direct_short", DP), ("short", "hops_short", C), ("short_shuffled", "hops_short_shuffled", C),
             ("short_shuffled_vs_short", "hops_short_shuffled", "hops_short"), ("short_shuffled_vs_all", "hops_short_shuffled", DP)]
ORDER = [C, "weights_pre", "weights_post", "shuffled_weights", "flat", "hops_short", "direct_short", "hops_short_shuffled", DP,
         "degree_preserving_flat"]
LABEL = {"weights_pre": "weights shuffled per source", "weights_post": "weights shuffled per target",
         "shuffled_weights": "all weights shuffled", "flat": "all weights equal", "hops_short": "4% moved: shorter paths",
         "direct_short": "4% moved: direct synapses", "hops_short_shuffled": "shorter paths + weights shuffled",
         DP: "all rewired", "degree_preserving_flat": "all rewired, weights equal"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp10", default="results/exp10")
    p.add_argument("--exp9", default="bluebear_results_exp9")
    p.add_argument("--exp4", default="bluebear_results_exp4/exp4_fro")
    p.add_argument("--out", default="docs/results_exp10")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    new = load(sorted(Path(a.exp10).glob("decoding/*/*.csv")))
    key = ["subnet", "subject", "seed"]
    old = load([f for r in (a.exp4, a.exp9) for sn in sorted(new.subnet.unique())
                for f in sorted(Path(r).glob(f"decoding/{sn}/*.csv"))])
    old = old[old.wiring.isin([C, DP, "shuffled_weights", "hops_short"])].merge(new[key].drop_duplicates(), on=key)
    d = pd.concat([new, old], ignore_index=True)
    assert not d.duplicated(key + ["wiring"]).any()
    t = d.groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()
    region = [s.rsplit("_", 1)[0] for s in t.index.get_level_values(0)]
    pooled = t.assign(region=region).groupby(["region", "subject"]).mean()
    rng = np.random.default_rng(0)
    rows = []
    for level, tab in [("region mean", pooled), ("subnet", t)]:
        for unit, x in tab.groupby(level=0):
            series = [(n, x[w] - x[r], w, r) for n, w, r in CONTRASTS]
            series.append(("gap_change", (x[DP] - x[C]) - (x["degree_preserving_flat"] - x["flat"]), "gap", "flat_gap"))
            for name, v, w, r in series:
                v = v.dropna().values
                if len(v) < 2:
                    continue
                lo, hi = boot(v, rng)
                rows.append(dict(level=level, unit=unit, contrast=name, wiring=w, reference=r, diff=v.mean(), ci_lo=lo, ci_hi=hi,
                                 wins=int((v > 0).sum()), n=len(v), p=wilcoxon(v).pvalue if (v != 0).any() else 1.0))
    lines = ["# Experiment 10: weight placement and direct synapses\n", "## Clean accuracy\n",
             d.pivot_table(index="subnet", columns="wiring", values="acc").reindex(columns=ORDER).round(3).to_markdown(), ""]
    if rows:
        st = pd.DataFrame(rows)
        st["p_holm"] = np.nan
        for _, idx in st.groupby(["level", "contrast"]).groups.items():
            st.loc[idx, "p_holm"] = holm(st.loc[idx, "p"].values)
        gap = st[st.contrast == "gap"].set_index("unit")["diff"]
        st["gap_closed"] = [r["diff"] / gap[r["unit"]] if r["reference"] == C else np.nan for _, r in st.iterrows()]
        st.to_csv(out / "paired_stats.csv", index=False)
        lines += ["## Paired contrasts\n", st.sort_values(["level", "contrast", "unit"]).round(4).to_markdown(index=False), ""]
        plot(t, out)
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def plot(t, out):
    """Accuracy minus connectome for every wiring, one panel per subnet, 95% bootstrap CI over subjects."""
    subs = [f"{r}_{s}" for r in ("sensorimotor", "central_complex") for s in (500, 1000, 2000)]
    subs = [s for s in subs if s in t.index.get_level_values(0)]
    rng = np.random.default_rng(0)
    order = [w for w in ORDER if w != C][::-1]
    fig, axes = plt.subplots(2, 3, figsize=(11, 7), sharex="row", sharey=True, squeeze=False)
    for ax, sn in zip(axes.ravel(), subs):
        x = t.loc[sn]
        for y, w in enumerate(order):
            v = 100 * (x[w] - x[C]).dropna().values
            if not len(v):
                continue
            c = "#111827" if w.startswith(DP) else "#c2410c" if w in ("hops_short", "direct_short", "hops_short_shuffled") else "#2563eb"
            lo, hi = boot(v, rng)
            ax.plot([lo, hi], [y, y], color=c, lw=2); ax.plot(v.mean(), y, "o", ms=7, color=c, mec="white")
        ax.axvline(0, color="#111827", lw=.8)
        ax.set_yticks(range(len(order)), [LABEL[w] for w in order], fontsize=8)
        name, size = sn.rsplit("_", 1)
        ax.set_title(f"{name.replace('_', ' ').capitalize()}, {size} neurons", fontsize=9, loc="left")
        ax.tick_params(axis="y", length=0); ax.grid(axis="x", color="#e5e7eb", lw=.6); ax.set_axisbelow(True)
        for s in ["top", "right", "left"]:
            ax.spines[s].set_visible(False)
    fig.supxlabel("accuracy minus connectome (points), 95% bootstrap CI over subjects", fontsize=9)
    fig.tight_layout(); fig.savefig(out / "remaining_gap.png", dpi=170); plt.close(fig)


if __name__ == "__main__":
    main()
