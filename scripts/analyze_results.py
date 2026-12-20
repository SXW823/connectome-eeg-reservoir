"""Analyse the BlueBEAR batch: decoding (clean + corrupted), pruning, hyperparameter sensitivity, wiring cost.

  python scripts/analyze_results.py bluebear_results docs/results_20261220
Statistics: per subject, average over seeds, then paired Wilcoxon signed-rank across the 9 subjects
(connectome vs each null), Holm-corrected within each subnet x measure.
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
dec = pd.concat([pd.read_csv(f) for f in sorted(root.glob("decoding/*/*.csv"))], ignore_index=True)
pru = pd.concat([pd.read_csv(f).assign(subnet=f.parent.name) for f in sorted(root.glob("pruning/*/*.csv"))],
                ignore_index=True)
NULLS = ["degree_preserving", "shuffled_weights", "erdos_renyi"]
WIRINGS = ["connectome"] + NULLS + ["no_recurrence"]
SUBNETS = ["sensorimotor_1000", "mushroom_body_1000", "central_complex_1000"]
COLORS = {"connectome": "#c2410c", "degree_preserving": "#2563eb", "shuffled_weights": "#7c3aed",
          "erdos_renyi": "#0891b2", "no_recurrence": "#9ca3af", "csp_lda": "#111827", "eegnet": "#6b7280"}
dec["name"] = np.where(dec.model == "reservoir", dec.wiring, dec.model)
lines = []


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1, run)
    return adj


def paired(table, measure):
    """table: subject x wiring (seed-averaged). Returns rows connectome - null."""
    rows = []
    for w in NULLS:
        diff = table["connectome"] - table[w]
        p = wilcoxon(diff).pvalue if (diff != 0).any() else 1.0
        rows.append(dict(measure=measure, null=w, mean_diff=diff.mean(), wins=int((diff > 0).sum()), p=p))
    adj = holm(np.array([r["p"] for r in rows]))
    for r, a in zip(rows, adj):
        r["p_holm"] = a
    return rows


stats = []
# ---- clean accuracy ----
clean = dec[dec.corruption == "clean"]
acc_tab = clean.groupby(["subnet", "name"]).acc.agg(["mean", "std"]).unstack(0)
lines.append("## Clean test accuracy (mean over 9 subjects x 5 seeds)\n")
lines.append(clean.pivot_table(index="name", columns="subnet", values="acc").round(3).reindex(WIRINGS + ["csp_lda", "eegnet"]).to_markdown())
for sn in SUBNETS:
    t = clean[(clean.subnet == sn) & (clean.model == "reservoir")].groupby(["subject", "wiring"]).acc.mean().unstack()
    stats += [dict(subnet=sn, **r) for r in paired(t, "clean_acc")]

# ---- robustness: accuracy retained under EEG-like noise ----
noise_levels = ["clean", "eeg_noise_10dB", "eeg_noise_5dB", "eeg_noise_0dB", "eeg_noise_-5dB"]
fig, axes = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)
for ax, sn in zip(axes, SUBNETS):
    d = dec[dec.subnet == sn]
    for name in WIRINGS + ["csp_lda", "eegnet"]:
        m = d[d.name == name].groupby("corruption").acc.mean().reindex(noise_levels)
        ax.plot(range(len(noise_levels)), m.values, "o-", color=COLORS[name], lw=2.2 if name == "connectome" else 1.3,
                ls="--" if name in ("csp_lda", "eegnet") else "-", label=name)
    ax.axhline(0.25, color="k", lw=0.6, ls=":")
    ax.set_xticks(range(len(noise_levels)), ["clean", "10", "5", "0", "-5"])
    ax.set_xlabel("EEG-like noise SNR (dB)"); ax.set_title(sn.replace("_1000", ""))
axes[0].set_ylabel("test accuracy (4 classes)")
axes[-1].legend(fontsize=7, frameon=False, loc="upper right")
fig.tight_layout(); fig.savefig(out / "noise_curves.png", dpi=150); plt.close(fig)

for sn in SUBNETS:
    d = dec[(dec.subnet == sn) & (dec.model == "reservoir")]
    piv = d.pivot_table(index=["subject", "seed"], columns=["wiring", "corruption"], values="acc")
    rel = {}
    for w in WIRINGS[:-1]:
        rel[w] = (piv[(w, "eeg_noise_0dB")] / piv[(w, "clean")]).groupby("subject").mean()
    stats += [dict(subnet=sn, **r) for r in paired(pd.DataFrame(rel), "retained_at_0dB")]

# ---- pruning (frozen and retrained readout) ----
fig, axes = plt.subplots(2, 3, figsize=(13, 7), sharex=True, sharey=True)
for j, sn in enumerate(SUBNETS):
    d = pru[pru.subnet == sn]
    for i, col in enumerate(["acc_frozen", "acc_retrained"]):
        ax = axes[i, j]
        for w in WIRINGS[:-1]:
            g = d[d.wiring == w].groupby("fraction")[col]
            m, se = g.mean(), g.std() / np.sqrt(g.count())
            ax.errorbar(m.index, m.values, yerr=se.values, color=COLORS[w], lw=2.2 if w == "connectome" else 1.3,
                        marker="o", ms=3, capsize=2, label=w)
        ax.axhline(0.25, color="k", lw=0.6, ls=":")
        ax.set_title(f"{sn.replace('_1000', '')}, {'frozen' if i == 0 else 'retrained'} readout", fontsize=9)
    axes[1, j].set_xlabel("fraction of neurons silenced")
axes[0, 0].set_ylabel("accuracy"); axes[1, 0].set_ylabel("accuracy")
axes[0, -1].legend(fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(out / "pruning_curves.png", dpi=150); plt.close(fig)
for sn in SUBNETS:
    d = pru[pru.subnet == sn]
    for col in ["acc_frozen", "acc_retrained"]:
        p = d.pivot_table(index=["subject", "seed"], columns=["wiring", "fraction"], values=col)
        auc = {w: p[w].mean(axis=1).groupby("subject").mean() for w in WIRINGS[:-1]}
        stats += [dict(subnet=sn, **r) for r in paired(pd.DataFrame(auc), f"pruning_auc_{col[4:]}")]

# ---- H3 sensitivity and H4 wiring cost ----
res_clean = clean[clean.model == "reservoir"]
for sn in SUBNETS:
    d = res_clean[res_clean.subnet == sn]
    for meas in ["grid_cv_std", "wiring_cost"]:
        t = d.groupby(["subject", "wiring"])[meas].mean().unstack()
        rows = paired(t, meas)
        stats += [dict(subnet=sn, **r) for r in rows]
lines.append("\n## Hyperparameter spread (std of inner-CV acc over grid) and wiring cost (sum |W| x rho)\n")
lines.append(res_clean.groupby(["subnet", "wiring"])[["grid_cv_std", "grid_cv_best", "wiring_cost", "rho", "reach_success"]]
             .mean().round(3).to_markdown())
lines.append("\n## Chosen spectral radius (count of runs)\n")
lines.append(res_clean.pivot_table(index=["subnet", "wiring"], columns="rho", values="acc", aggfunc="count").fillna(0).astype(int).to_markdown())

S = pd.DataFrame(stats)
S.to_csv(out / "paired_stats.csv", index=False)
lines.append("\n## Connectome minus null, paired over 9 subjects (Wilcoxon, Holm within subnet x measure)\n")
lines.append(S.round(4).to_markdown(index=False))
(out / "summary.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
