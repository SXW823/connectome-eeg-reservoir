"""Analyse experiment 6: few-shot learning curves (6a) and leave-one-subject-out (6b).

  python scripts/analyze_exp6.py results/exp6 docs/results_exp6
expects <root>/fewshot/<subnet>/s*.csv and optionally <root>/loso/<subnet>/s*.csv.
Per subject, accuracies are averaged over resamples (seeds x draws); then paired Wilcoxon over subjects. The two
pre-registered comparisons are connectome minus degree-preserving and minus reciprocity-preserving, Holm-corrected
within subnet x input x measure; other nulls are descriptive. Every difference gets a subject-level bootstrap 95% CI.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

root, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
PRIMARY = ["degree_preserving", "reciprocity_preserving"]
OTHER = ["shuffled_weights", "erdos_renyi"]
WIRINGS = ["connectome"] + PRIMARY + OTHER + ["no_recurrence"]
COLORS = {"connectome": "#c2410c", "reciprocity_preserving": "#16a34a", "degree_preserving": "#2563eb",
          "shuffled_weights": "#7c3aed", "erdos_renyi": "#0891b2", "no_recurrence": "#9ca3af", "csp_lda": "#111827",
          "eegnet": "#6b7280"}
REGION_ORDER = ["sensorimotor", "mushroom_body", "central_complex"]


def holm(ps):
    ps = np.asarray(ps, float); order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1, run)
    return adj


def boot_ci(x, n=10000, seed=0):
    x = np.asarray(x, float)
    m = np.random.default_rng(seed).choice(x, (n, len(x))).mean(1)
    return np.percentile(m, [2.5, 97.5])


def paired(t, a, b):
    """t: subject x model table. Returns stats of t[a] - t[b]."""
    diff = (t[a] - t[b]).dropna()
    p = wilcoxon(diff).pvalue if len(diff) > 1 and (diff != 0).any() else 1.0
    lo, hi = boot_ci(diff)
    return dict(mean_diff=diff.mean(), ci_lo=lo, ci_hi=hi, wins=int((diff > 0).sum()), n=len(diff), p=p)


def load(kind):
    files = sorted(root.glob(f"{kind}/*/s*.csv"))
    if not files:
        return None
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    d["name"] = np.where(d.model == "reservoir", d.wiring, d.model)
    return d


def subnet_order(names):
    key = lambda s: (REGION_ORDER.index(s.rsplit("_", 1)[0]) if s.rsplit("_", 1)[0] in REGION_ORDER else 9,
                     int(s.rsplit("_", 1)[1]))
    return sorted(names, key=key)


lines = ["# Experiment 6\n"]
fs = load("fewshot")
stats = []
if fs is not None:
    res = fs[fs.model == "reservoir"]
    base = fs[fs.model != "reservoir"]
    # baselines do not depend on the reservoir input: copy them into each input for the tables
    fs2 = pd.concat([res] + [base.assign(input=i) for i in res.input.unique()], ignore_index=True)
    subj = fs2.groupby(["subnet", "input", "n_per_class", "subject", "name"]).acc.mean().reset_index()
    sizes = sorted(subj.n_per_class.unique())
    nets = subnet_order(subj.subnet.unique())
    inputs = [i for i in ["csp", "envelope"] if i in set(subj.input)]
    lines.append(f"Few-shot: {fs.subject.nunique()} subjects, trials per class {sizes}, "
                 f"{fs[fs.model == 'reservoir'].groupby(['subject', 'subnet', 'input', 'n_per_class'])['resample'].nunique().median():.0f} "
                 "resamples per size (1 at the full size).\n")
    lines.append("## Mean test accuracy (session 1), by trials per class\n")
    lines.append(subj.pivot_table(index=["subnet", "input", "name"], columns="n_per_class", values="acc")
                 .round(3).to_markdown())

    # area under the learning curve = mean over sizes, per subject
    aulc = subj.groupby(["subnet", "input", "subject", "name"]).acc.mean().reset_index()
    for (sn, inp), d in aulc.groupby(["subnet", "input"]):
        t = d.pivot(index="subject", columns="name", values="acc")
        for group, nulls in [("primary", PRIMARY), ("descriptive", OTHER)]:
            rows = [dict(subnet=sn, input=inp, measure="aulc", n_per_class="all", comparison=f"connectome - {w}",
                         group=group, **paired(t, "connectome", w)) for w in nulls if w in t and "connectome" in t]
            for r, a in zip(rows, holm([r["p"] for r in rows])):
                r["p_holm"] = a if group == "primary" else np.nan
            stats += rows
    for (sn, inp, n), d in subj.groupby(["subnet", "input", "n_per_class"]):
        t = d.pivot(index="subject", columns="name", values="acc")
        rows = [dict(subnet=sn, input=inp, measure="acc", n_per_class=n, comparison=f"connectome - {w}",
                     group="primary", **paired(t, "connectome", w)) for w in PRIMARY if w in t and "connectome" in t]
        for r, a in zip(rows, holm([r["p"] for r in rows])):
            r["p_holm"] = a
        stats += rows
        # F3: reservoirs vs CSP+LDA in the few-shot regime
        if "csp_lda" in t:
            for w in ["connectome", "degree_preserving"]:
                if w in t:
                    stats.append(dict(subnet=sn, input=inp, measure="acc", n_per_class=n,
                                      comparison=f"{w} - csp_lda", group="vs_baseline", **paired(t, w, "csp_lda"),
                                      p_holm=np.nan))

    # learning curves
    fig, axes = plt.subplots(len(inputs), len(nets), figsize=(4.2 * len(nets), 3.4 * len(inputs)), squeeze=False,
                             sharey=True)
    for i, inp in enumerate(inputs):
        for j, sn in enumerate(nets):
            ax = axes[i, j]
            m = subj[(subj.subnet == sn) & (subj.input == inp)].groupby(["name", "n_per_class"]).acc
            mean, sem = m.mean().unstack(), m.sem().unstack()
            for w in WIRINGS + ["csp_lda", "eegnet"]:
                if w not in mean.index:
                    continue
                x = mean.columns.values; ok = ~np.isnan(mean.loc[w].values)
                ax.errorbar(x[ok], mean.loc[w].values[ok], yerr=sem.loc[w].values[ok], color=COLORS[w],
                            lw=2.2 if w == "connectome" else 1.3, ls="--" if w in ("csp_lda", "eegnet") else "-",
                            marker="o", ms=3, capsize=2, label=w)
            ax.set_xscale("log"); ax.xaxis.set_minor_locator(NullLocator()); ax.set_xticks(sizes); ax.set_xticklabels(sizes); ax.axhline(0.25, color="k", lw=0.5)
            ax.set_title(f"{sn}, input={inp}", fontsize=10); ax.grid(alpha=0.3)
            if j == 0:
                ax.set_ylabel("test accuracy (session 1)")
            if i == len(inputs) - 1:
                ax.set_xlabel("training trials per class")
    axes[0, -1].legend(fontsize=7, loc="lower right")
    fig.tight_layout(); fig.savefig(out / "learning_curves.png", dpi=150); plt.close(fig)

    # difference curves: connectome minus each primary null, with bootstrap CIs
    st = pd.DataFrame([s for s in stats if s["measure"] == "acc" and s["group"] == "primary"])
    fig, axes = plt.subplots(len(inputs), len(PRIMARY), figsize=(5 * len(PRIMARY), 3.4 * len(inputs)), squeeze=False,
                             sharey=True)
    netcol = dict(zip(nets, ["#c2410c", "#16a34a", "#2563eb", "#7c3aed", "#0891b2", "#9ca3af"]))
    for i, inp in enumerate(inputs):
        for j, w in enumerate(PRIMARY):
            ax = axes[i, j]
            for sn in nets:
                d = st[(st.subnet == sn) & (st.input == inp) & (st.comparison == f"connectome - {w}")]
                d = d.sort_values("n_per_class")
                if d.empty:
                    continue
                x = d.n_per_class.astype(float).values
                ax.plot(x, 100 * d.mean_diff, marker="o", color=netcol[sn], label=sn)
                ax.fill_between(x, 100 * d.ci_lo, 100 * d.ci_hi, color=netcol[sn], alpha=0.15)
            ax.axhline(0, color="k", lw=0.8); ax.set_xscale("log"); ax.xaxis.set_minor_locator(NullLocator()); ax.set_xticks(sizes); ax.set_xticklabels(sizes)
            ax.set_title(f"connectome - {w}, input={inp}", fontsize=10); ax.grid(alpha=0.3)
            ax.set_xlabel("training trials per class")
            if j == 0:
                ax.set_ylabel("accuracy difference (points)")
    axes[0, 0].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out / "difference_curves.png", dpi=150); plt.close(fig)

lo = load("loso")
if lo is not None:
    subj = lo.groupby(["subnet", "k_per_class", "subject", "name"]).acc.mean().reset_index()
    lines.append("\n## Leave-one-subject-out: mean accuracy by target calibration trials per class\n")
    lines.append(subj.pivot_table(index=["subnet", "name"], columns="k_per_class", values="acc").round(3).to_markdown())
    for (sn, k), d in subj.groupby(["subnet", "k_per_class"]):
        t = d.pivot(index="subject", columns="name", values="acc")
        rows = [dict(subnet=sn, input="csp", measure="loso_acc", n_per_class=k, comparison=f"connectome - {w}",
                     group="primary", **paired(t, "connectome", w)) for w in PRIMARY if w in t and "connectome" in t]
        for r, a in zip(rows, holm([r["p"] for r in rows])):
            r["p_holm"] = a
        stats += rows
    nets = subnet_order(subj.subnet.unique())
    fig, axes = plt.subplots(1, len(nets), figsize=(4.2 * len(nets), 3.4), squeeze=False, sharey=True)
    for j, sn in enumerate(nets):
        ax = axes[0, j]
        m = subj[subj.subnet == sn].groupby(["name", "k_per_class"]).acc
        mean, sem = m.mean().unstack(), m.sem().unstack()
        ks = mean.columns.values
        names = [w for w in WIRINGS + ["csp_lda"] if w in mean.index]
        width = 0.8 / len(names)
        for q, w in enumerate(names):
            ax.errorbar(np.arange(len(ks)) + (q - len(names) / 2 + 0.5) * width, mean.loc[w], yerr=sem.loc[w],
                        fmt="o", color=COLORS[w], ms=4, capsize=2, label=w)
        ax.set_xticks(range(len(ks))); ax.set_xticklabels(ks); ax.axhline(0.25, color="k", lw=0.5)
        ax.set_xlabel("target calibration trials per class"); ax.set_title(sn, fontsize=10); ax.grid(alpha=0.3, axis="y")
        if j == 0:
            ax.set_ylabel("test accuracy (target session 1)")
    axes[0, -1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out / "loso.png", dpi=150); plt.close(fig)

if stats:
    st = pd.DataFrame(stats)
    st.to_csv(out / "paired_stats.csv", index=False)
    show = ["subnet", "input", "measure", "n_per_class", "comparison", "mean_diff", "ci_lo", "ci_hi", "wins", "n",
            "p", "p_holm"]
    lines.append("\n## Pre-registered comparisons (area under the learning curve, Holm over the two primary nulls)\n")
    lines.append(st[(st.measure == "aulc")][show].round(4).to_markdown(index=False))
    lines.append("\n## Connectome minus primary nulls at each training size\n")
    lines.append(st[(st.measure == "acc") & (st.group == "primary")][show].round(4).to_markdown(index=False))
    lines.append("\n## Reservoir minus CSP+LDA (F3, descriptive)\n")
    lines.append(st[st.group == "vs_baseline"][show].round(4).to_markdown(index=False))
    if (st.measure == "loso_acc").any():
        lines.append("\n## Leave-one-subject-out, connectome minus primary nulls\n")
        lines.append(st[st.measure == "loso_acc"][show].round(4).to_markdown(index=False))
(out / "summary.md").write_text("\n".join(lines) + "\n")
print(f"wrote {out}")
