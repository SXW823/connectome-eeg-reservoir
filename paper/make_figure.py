"""Figure 1 of the paper, computed from the raw per-run results.  python paper/make_figure.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_exp8 import boot  # noqa: E402
from analyze_exp11 import CX, GAPS, PRIMARY, SM, load  # noqa: E402

SETS = [("BCI IV 2a, n = 9 (discovery)", ["bluebear_results_exp4/exp4_fro", "bluebear_results_exp9", "bluebear_results_exp10"], "#9dbfe8", "o"),
        ("Zhou et al., n = 20 (replication 1)", ["bluebear_results_exp11"], "#8c8c86", "s"),
        ("High-Gamma, n = 14 (replication 2)", ["bluebear_results_exp12"], "#1f66c1", "D")]
ROWS = [("G_SM", "Deficit: random graph − connectome"), ("P1", "P1: shorter paths − control"), ("P3", "P3: shorter paths − shuffled weights"),
        ("G_CX", "Deficit: random graph − connectome"), ("P2", "P2: shuffled weights − connectome"), ("P4", "P4: shuffled weights − shorter paths")]
DEF = {t[0]: t[1:4] for t in GAPS + [p[:4] for p in PRIMARY]}

plt.rcParams.update({"font.size": 8, "font.family": "serif", "pdf.fonttype": 42})
fig, ax = plt.subplots(figsize=(6.3, 3.5))
rng = np.random.default_rng(0)
base = [-(i + (0.8 if i > 2 else 0)) for i in range(6)]
for j, (name, roots, color, marker) in enumerate(SETS):
    res, _ = load([f for r in roots for n in SM + CX for f in sorted((ROOT / r).glob(f"decoding/{n}/s*.csv"))])
    t = res.drop_duplicates(["subnet", "subject", "seed", "wiring"]).groupby(["subnet", "subject", "wiring"]).acc.mean().unstack()
    for i, (k, _) in enumerate(ROWS):
        units, w, ref = DEF[k]
        x = t.loc[units].groupby("subject").mean()
        v = 100 * (x[w] - x[ref]).values
        lo, hi = boot(v, rng)
        y = base[i] + 0.24 * (1 - j)
        ax.plot([lo, hi], [y, y], color=color, lw=1.6, zorder=2)
        ax.plot(v.mean(), y, marker, color=color, ms=4.5, zorder=3, label=name if i == 0 else None)
        print(name, k, round(v.mean(), 2), round(lo, 2), round(hi, 2))
ax.axvline(0, color="0.4", lw=0.8, zorder=1)
ax.set_yticks(base, [r[1] for r in ROWS])
for y, s in ((0.62, "Sensorimotor"), (-3.18, "Central complex")):
    ax.text(-0.01, y, s, transform=ax.get_yaxis_transform(), ha="right", va="center", fontweight="bold")
ax.set_ylim(-6.3, 0.85); ax.set_xlabel("Difference in accuracy (percentage points)")
ax.grid(axis="x", color="0.9", lw=0.6); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=7, handletextpad=0.3, columnspacing=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(Path(__file__).parent / "figure1.pdf", metadata={"CreationDate": None})
