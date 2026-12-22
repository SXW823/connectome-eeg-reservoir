"""Analyse experiment 7 (mechanism).

  python scripts/analyze_exp7.py --exp45 bluebear_results_exp4 --exp7 results/exp7 \
      --graph docs/results_exp7/graph_mechanism.csv --out docs/results_exp7

Parts (each runs only if its inputs exist):
  A  graph statistics vs accuracy gap: for the nine exp4/5 subnets, connectome-minus-null difference in each
     graph statistic against the connectome-minus-null accuracy gap (Spearman over subnets, per null and pooled)
  B  decoding on the new subnets (exp7/decoding/<subnet>/): disjoint-input/readout mushroom body and central
     complex, and the PN->KC->MBON circuit (with and without k-WTA); paired Wilcoxon, Holm within subnet
  D  dynamics at tuned hyperparameters (exp7/dynamics/<subnet>/): participation ratio, eigenvector
     localisation, memory capacity; connectome vs nulls, and the same Spearman test against the accuracy gap
  C  cell-type lesions (exp7/lesions/<subnet>/): accuracy drop of each group lesion vs its size-matched random
     lesion, frozen and retrained readout, paired over subjects
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon

COLORS = {"connectome": "#c2410c", "reciprocity_preserving": "#16a34a", "degree_preserving": "#2563eb",
          "shuffled_weights": "#7c3aed", "erdos_renyi": "#0891b2", "no_recurrence": "#9ca3af",
          "pn_kc_random": "#db2777", "no_apl": "#ca8a04"}
STATS = ["io_overlap", "direct_in_out", "reciprocity", "hops_in_out", "reach_in_out", "scc_frac", "cycle3",
         "unit_radius_fro", "nonnormality", "out_energy_0.5", "out_tail_0.5", "out_rank_0.5", "out_energy_0.9",
         "out_tail_0.9", "out_rank_0.9"]


def holm(ps):
    ps = np.asarray(ps, float); order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1, run)
    return adj


def pval(diff):
    diff = np.asarray(diff)
    return wilcoxon(diff).pvalue if len(diff) > 1 and (diff != 0).any() else 1.0


def paired(t, ref, others):
    rows = []
    for w in others:
        if w not in t or ref not in t:
            continue
        d = (t[ref] - t[w]).dropna()
        rows.append(dict(ref=ref, other=w, mean_diff=d.mean(), wins=int((d > 0).sum()), n=len(d), p=pval(d)))
    for r, a in zip(rows, holm([r["p"] for r in rows]) if rows else []):
        r["p_holm"] = a
    return rows


def part_a(exp45, graph, out, lines):
    frames = [pd.read_csv(f).assign(norm=norm) for norm in ["radius", "fro"]
              for f in sorted(Path(exp45).glob(f"exp[45]_{norm}/decoding/*/*.csv"))]
    dec = pd.concat(frames, ignore_index=True)
    dec = dec[(dec.model == "reservoir") & (dec.corruption == "clean")]
    acc = dec.groupby(["norm", "subnet", "wiring"]).acc.mean().unstack()
    g = pd.read_csv(graph).groupby(["subnet", "wiring"])[STATS].mean()
    rows = []
    for norm in ["fro", "radius"]:
        for sn in acc.loc[norm].index:
            for w in ["degree_preserving", "reciprocity_preserving", "erdos_renyi"]:
                if (sn, w) not in g.index:
                    continue
                r = dict(norm=norm, subnet=sn, null=w, acc_gap=acc.loc[(norm, sn), "connectome"] - acc.loc[(norm, sn), w])
                r.update({f"d_{s}": g.loc[(sn, "connectome"), s] - g.loc[(sn, w), s] for s in STATS})
                r.update({f"conn_{s}": g.loc[(sn, "connectome"), s] for s in STATS})
                rows.append(r)
    df = pd.DataFrame(rows)
    df.to_csv(out / "gap_vs_graph.csv", index=False)
    corr = []
    for norm in ["fro", "radius"]:
        d = df[df.norm == norm]
        for s in STATS:
            r = dict(norm=norm, stat=s)
            for w in ["degree_preserving", "reciprocity_preserving", "erdos_renyi"]:
                x = d[d.null == w]
                r[f"rho_{w}"] = spearmanr(x[f"d_{s}"], x.acc_gap).statistic if x[f"d_{s}"].nunique() > 1 else np.nan
            r["rho_pooled"] = spearmanr(d[f"d_{s}"], d.acc_gap).statistic if d[f"d_{s}"].nunique() > 1 else np.nan
            r["p_pooled"] = spearmanr(d[f"d_{s}"], d.acc_gap).pvalue if d[f"d_{s}"].nunique() > 1 else np.nan
            corr.append(r)
    corr = pd.DataFrame(corr)
    corr.to_csv(out / "gap_vs_graph_spearman.csv", index=False)
    lines += ["## A. Graph statistics vs accuracy gap (9 exp4/5 subnets)\n",
              "Spearman correlation over subnets between the connectome-minus-null difference in a statistic and the "
              "connectome-minus-null clean-accuracy gap (pooled: 27 points, 9 subnets x 3 nulls, not independent).\n",
              corr.round(3).to_markdown(index=False), "\n### Statistic per subnet (seed mean)\n",
              g.round(3).to_markdown(), ""]
    top = (corr[corr.norm == "fro"].assign(a=lambda x: x.rho_pooled.abs()).sort_values("a", ascending=False)
           .stat.head(6).tolist())
    d = df[df.norm == "fro"]
    fig, axes = plt.subplots(2, 3, figsize=(12, 7.5))
    for ax, s in zip(axes.ravel(), top):
        for w, m in zip(["degree_preserving", "reciprocity_preserving", "erdos_renyi"], "osD"):
            x = d[d.null == w]
            ax.scatter(x[f"d_{s}"], 100 * x.acc_gap, marker=m, color=COLORS[w], label=w, s=30)
            for _, r in x.iterrows():
                lab = r.subnet.replace("sensorimotor", "SM").replace("mushroom_body", "MB").replace("central_complex", "CX")
                ax.annotate(lab, (r[f"d_{s}"], 100 * r.acc_gap), fontsize=6, alpha=0.6)
        ax.axhline(0, color="k", lw=0.6); ax.axvline(0, color="k", lw=0.6, ls=":")
        ax.set_xlabel(f"connectome - null: {s}"); ax.set_ylabel("accuracy gap (points)")
        rr = corr[(corr.norm == "fro") & (corr.stat == s)].rho_pooled.iloc[0]
        ax.set_title(f"{s}  (Spearman {rr:+.2f})", fontsize=9)
    axes[0, 0].legend(fontsize=7, frameon=False)
    fig.tight_layout(); fig.savefig(out / "gap_vs_graph.png", dpi=150); plt.close(fig)


def part_b(root, out, lines):
    files = sorted(Path(root).glob("**/decoding/*/*.csv"))
    if not files:
        return
    dec = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    dec = dec[(dec.model == "reservoir") & (dec.corruption == "clean")]
    dec["tag"] = dec.get("tag", pd.Series("", index=dec.index)).fillna("")
    dec["variant"] = np.where(dec.tag != "", dec.wiring + "+" + dec.tag, dec.wiring)
    lines += ["## B. Decoding on the new subnets (clean accuracy, mean over subjects x seeds)\n",
              dec.pivot_table(index="variant", columns="subnet", values="acc").round(3).to_markdown(), ""]
    rows = []
    for sn, d in dec.groupby("subnet"):
        t = d.groupby(["subject", "variant"]).acc.mean().unstack()
        for ref in [v for v in ["connectome", "connectome+kwta0.1"] if v in t]:
            others = [v for v in t.columns if v != ref and v.endswith("kwta0.1") == ref.endswith("kwta0.1")]
            if ref == "connectome+kwta0.1":
                others.append("connectome")
            for r in paired(t, ref, others):
                rows.append(dict(subnet=sn, **r))
    st = pd.DataFrame(rows)
    st.to_csv(out / "paired_stats_decoding.csv", index=False)
    lines += ["### Paired over subjects (ref minus other; Holm within subnet x ref)\n", st.round(4).to_markdown(index=False), ""]


def part_c(root, out, lines):
    files = sorted(Path(root).glob("**/lesions/*/*.csv"))
    if not files:
        return
    les = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    les = les[les.pool != "none"]
    rows = []
    for (sn, w, pool, g, f), d in les.groupby(["subnet", "wiring", "pool", "matched_to", "fraction"]):
        tg = d[d.target == g].groupby("subject")[["acc_intact", "acc_frozen", "acc_retrained"]].mean()
        rd = d[d.target == "random"].groupby("subject")[["acc_frozen", "acc_retrained"]].mean()
        r = dict(subnet=sn, wiring=w, pool=pool, group=g, fraction=f, n_lesioned=int(d.n_lesioned.iloc[0]),
                 intact=tg.acc_intact.mean())
        for m in ["frozen", "retrained"]:
            diff = tg[f"acc_{m}"] - rd[f"acc_{m}"]  # group lesion minus random lesion: < 0 = group matters more
            r.update({f"drop_group_{m}": (tg.acc_intact - tg[f"acc_{m}"]).mean(),
                      f"drop_random_{m}": (tg.acc_intact - rd[f"acc_{m}"]).mean(),
                      f"group_minus_random_{m}": diff.mean(), f"p_{m}": pval(diff.dropna())})
        rows.append(r)
    st = pd.DataFrame(rows)
    for m in ["frozen", "retrained"]:
        st[f"p_holm_{m}"] = np.nan
        for _, idx in st.groupby(["subnet", "wiring", "pool"]).groups.items():
            st.loc[idx, f"p_holm_{m}"] = holm(st.loc[idx, f"p_{m}"].values)
    st.to_csv(out / "lesion_stats.csv", index=False)
    lines += ["## C. Cell-type lesions (accuracy drop from intact; group vs size-matched random)\n",
              "group_minus_random < 0: lesioning that group hurts more than lesioning as many random neurons.\n",
              st.round(3).to_markdown(index=False), ""]
    # connectome vs degree-preserving: drop after the same lesion
    cmp = []
    for (sn, pool, tgt, g, f), d in les.groupby(["subnet", "pool", "target", "matched_to", "fraction"]):
        t = d.groupby(["subject", "wiring"])[["acc_intact", "acc_frozen", "acc_retrained"]].mean()
        for m in ["frozen", "retrained"]:
            drop = (t.acc_intact - t[f"acc_{m}"]).unstack()
            if {"connectome", "degree_preserving"} <= set(drop.columns):
                diff = drop.degree_preserving - drop.connectome  # > 0: connectome loses less
                cmp.append(dict(subnet=sn, pool=pool, target=tgt, group=g, fraction=f, readout=m,
                                conn_drop=drop.connectome.mean(), dp_drop=drop.degree_preserving.mean(),
                                conn_advantage=diff.mean(), wins=int((diff > 0).sum()), p=pval(diff.dropna())))
    if cmp:
        cmp = pd.DataFrame(cmp)
        cmp.to_csv(out / "lesion_conn_vs_dp.csv", index=False)
        lines += ["### Robustness: drop(degree-preserving) - drop(connectome) after the same lesion\n",
                  cmp.round(3).to_markdown(index=False), ""]
    subs = sorted(les.subnet.unique())
    fig, axes = plt.subplots(2, len(subs), figsize=(4.2 * len(subs), 7), squeeze=False, sharey="row")
    for j, sn in enumerate(subs):
        for i, m in enumerate(["frozen", "retrained"]):
            ax = axes[i, j]
            d = st[(st.subnet == sn) & (st.pool == "nonio") & (st.fraction == st.fraction.max())]
            groups = sorted(d.group.unique()); x = np.arange(len(groups)); wds = sorted(d.wiring.unique())
            for k, w in enumerate(wds):
                e = d[d.wiring == w].set_index("group").reindex(groups)
                ax.bar(x + k * 0.2 - 0.3, 100 * e[f"drop_group_{m}"], 0.2, color=COLORS.get(w, "gray"), label=f"{w}: group")
                ax.bar(x + k * 0.2 - 0.3 + 0.4, 100 * e[f"drop_random_{m}"], 0.2, color=COLORS.get(w, "gray"), alpha=0.4,
                       label=f"{w}: matched random")
            ax.set_xticks(x, groups, rotation=20, fontsize=8); ax.axhline(0, color="k", lw=0.6)
            ax.set_title(f"{sn}, {m} readout, whole group", fontsize=9)
            if j == 0:
                ax.set_ylabel("accuracy drop (points)")
    axes[0, 0].legend(fontsize=6, frameon=False)
    fig.tight_layout(); fig.savefig(out / "lesions.png", dpi=150); plt.close(fig)


DYN = ["lead_neff", "top10_neff", "lead_top10_mass", "core_reciprocity", "core_density", "eff_radius", "pr_all",
       "pr_all_frac", "pr_out", "pr_out_frac", "pr_feat", "active_frac", "mc_out", "mc_all", "mc_out_half"]


def part_d(root, exp45, out, lines):
    files = sorted(Path(root).glob("**/dynamics/*/*.csv"))
    if not files:
        return
    dyn = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    stats = [c for c in DYN if c in dyn]
    lines += ["## D. Dynamics at each wiring's tuned hyperparameters (mean over subjects x seeds)\n",
              dyn.groupby(["subnet", "wiring"])[stats].mean().round(3).to_markdown(), ""]
    rows = []
    for sn, d in dyn.groupby("subnet"):
        for st in stats:
            t = d.groupby(["subject", "wiring"])[st].mean().unstack()
            for r in paired(t, "connectome", [w for w in t.columns if w != "connectome"]):
                rows.append(dict(subnet=sn, stat=st, **r))
    pt = pd.DataFrame(rows)
    pt.to_csv(out / "dynamics_paired.csv", index=False)
    lines += ["### Connectome minus null (paired over subjects)\n",
              pt.pivot_table(index=["subnet", "other"], columns="stat", values="mean_diff").round(3).to_markdown(), ""]
    if exp45 and Path(exp45).exists():
        frames = [pd.read_csv(f) for f in sorted(Path(exp45).glob("exp[45]_fro/decoding/*/*.csv"))]
        dec = pd.concat(frames, ignore_index=True)
        dec = dec[(dec.model == "reservoir") & (dec.corruption == "clean")]
        # restrict accuracy to the same subjects and seeds as the dynamics runs
        keys = dyn[["subject", "seed"]].drop_duplicates()
        dec = dec.merge(keys, on=["subject", "seed"])
        acc = dec.groupby(["subnet", "wiring"]).acc.mean()
        m = dyn.groupby(["subnet", "wiring"])[stats].mean()
        rr = []
        for sn in m.index.get_level_values(0).unique():
            for w in ["degree_preserving", "reciprocity_preserving", "erdos_renyi", "shuffled_weights"]:
                if (sn, w) in m.index and (sn, w) in acc.index:
                    rr.append(dict(subnet=sn, null=w, acc_gap=acc[(sn, "connectome")] - acc[(sn, w)],
                                   **{f"d_{x}": m.loc[(sn, "connectome"), x] - m.loc[(sn, w), x] for x in stats}))
        rr = pd.DataFrame(rr)
        rr.to_csv(out / "gap_vs_dynamics.csv", index=False)
        cor = pd.DataFrame([dict(stat=x, rho=spearmanr(rr[f"d_{x}"], rr.acc_gap).statistic,
                                 p=spearmanr(rr[f"d_{x}"], rr.acc_gap).pvalue) for x in stats])
        lines += ["### Spearman over subnet x null: connectome-minus-null dynamics vs accuracy gap (fro)\n",
                  cor.round(3).to_markdown(index=False), ""]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp45", default="bluebear_results_exp4")
    p.add_argument("--exp7", default="results/exp7")
    p.add_argument("--graph", default="docs/results_exp7/graph_mechanism.csv")
    p.add_argument("--out", default="docs/results_exp7")
    a = p.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    lines = ["# Experiment 7: mechanism\n"]
    if Path(a.graph).exists() and Path(a.exp45).exists():
        part_a(a.exp45, a.graph, out, lines)
    part_b(a.exp7, out, lines)
    part_c(a.exp7, out, lines)
    part_d(a.exp7, a.exp45, out, lines)
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
