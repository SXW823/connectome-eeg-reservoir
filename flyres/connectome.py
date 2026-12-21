"""Load the MaleCNS connectome and extract signed subnetworks.

Data: MaleCNS v1.0 flat-connectome feather files, public bucket gs://flyem-male-cns/v1.0/connectome-data/flat-connectome/
Sign convention follows Shiu et al. (Nature 2024): acetylcholine excitatory, GABA and glutamate inhibitory,
other transmitters excitatory (modulatory transmitters are rare among fast synapses and are flagged in metadata).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp

ANN = "body-annotations-male-cns-v1.0-minconf-0.5.feather"
NT = "body-neurotransmitters-male-cns-v1.0.feather"
WEIGHTS = "connectome-weights-male-cns-v1.0-minconf-0.5-traced-only.feather"

INHIBITORY = {"gaba", "glutamate"}


@dataclass
class Subnet:
    """A signed directed subnetwork. W[i, j] = signed synapse count from neuron j to neuron i."""

    name: str
    body_ids: np.ndarray
    W: sp.csr_matrix
    meta: pd.DataFrame
    input_idx: np.ndarray  # neurons that receive external (EEG) input
    output_idx: np.ndarray  # neurons read out as "motor" output (descending / motor neurons)
    info: dict = field(default_factory=dict)

    @property
    def n(self) -> int:
        return len(self.body_ids)

    def save(self, path: str | Path) -> None:
        path = Path(path)
        sp.save_npz(path.with_suffix(".W.npz"), self.W)
        self.meta.to_csv(path.with_suffix(".meta.csv"), index=False)
        np.savez(path.with_suffix(".idx.npz"), body_ids=self.body_ids, input_idx=self.input_idx,
                 output_idx=self.output_idx)

    @classmethod
    def load(cls, path: str | Path, name: str | None = None) -> "Subnet":
        path = Path(path)
        W = sp.load_npz(path.with_suffix(".W.npz")).tocsr()
        meta = pd.read_csv(path.with_suffix(".meta.csv"))
        idx = np.load(path.with_suffix(".idx.npz"))
        return cls(name or path.stem, idx["body_ids"], W, meta, idx["input_idx"], idx["output_idx"])


class Connectome:
    def __init__(self, data_dir: str | Path, min_weight: int = 5):
        d = Path(data_dir)
        ann = pd.read_feather(d / ANN, columns=["bodyId", "superclass", "class", "type", "somaSide", "status"])
        nt = pd.read_feather(d / NT, columns=["body", "consensus_nt", "predicted_nt"])
        nt["nt"] = nt["consensus_nt"].fillna(nt["predicted_nt"]).fillna("unknown")
        ann = ann.merge(nt[["body", "nt"]], left_on="bodyId", right_on="body", how="left").drop(columns="body")
        ann["nt"] = ann["nt"].fillna("unknown")
        ann["sign"] = np.where(ann["nt"].isin(INHIBITORY), -1, 1)
        self.ann = ann.set_index("bodyId")
        w = pd.read_feather(d / WEIGHTS, columns=["body_pre", "body_post", "weight"])
        w = w[(w.weight >= min_weight) & (w.body_pre != w.body_post)]
        known = set(self.ann.index)
        self.edges = w[w.body_pre.isin(known) & w.body_post.isin(known)].reset_index(drop=True)
        self.min_weight = min_weight

    # ---------- subnet selection ----------
    def _build(self, name: str, ids: np.ndarray, input_mask: np.ndarray, output_mask: np.ndarray,
               info: dict) -> Subnet:
        ids = np.asarray(ids)
        pos = pd.Series(np.arange(len(ids)), index=ids)
        e = self.edges[self.edges.body_pre.isin(pos.index) & self.edges.body_post.isin(pos.index)]
        pre = pos[e.body_pre.values].values
        post = pos[e.body_post.values].values
        sign = self.ann.loc[e.body_pre.values, "sign"].values
        W = sp.csr_matrix((e.weight.values * sign, (post, pre)), shape=(len(ids), len(ids)), dtype=np.float64)
        meta = self.ann.loc[ids].reset_index()
        inp = np.flatnonzero(input_mask)
        out = np.flatnonzero(output_mask)
        info = {**info, "n": len(ids), "edges": int(W.nnz), "min_weight": self.min_weight,
                "frac_inhibitory_edges": float((W.data < 0).mean()) if W.nnz else 0.0}
        return Subnet(name, ids, W, meta, inp, out, info)

    def sensorimotor(self, n: int = 2000, seed: int = 0) -> Subnet:
        """Central-brain pathway from sensory neurons to descending neurons (DNs).

        Keeps all DNs plus the central neurons with the most synapses onto DNs (one and two hops upstream),
        plus the sensory neurons that feed most strongly into that set. Sensory neurons receive EEG input; DNs are outputs.
        """
        a, e = self.ann, self.edges
        dn = a.index[a.superclass == "descending_neuron"].values
        central = set(a.index[a.superclass.isin(["cb_intrinsic", "visual_projection", "ascending_neuron"])])
        sensory = set(a.index[a.superclass.isin(["cb_sensory", "sensory_ascending"])])
        n_dn = min(len(dn), n // 5)
        # DNs with the most input
        to_dn = e[e.body_post.isin(dn)]
        dn = to_dn.groupby("body_post").weight.sum().sort_values(ascending=False).index.values[:n_dn]
        n_sens = n // 10
        n_mid = n - n_dn - n_sens
        hop1 = e[e.body_post.isin(dn) & e.body_pre.isin(central)].groupby("body_pre").weight.sum()
        hop2 = e[e.body_post.isin(hop1.index) & e.body_pre.isin(central)].groupby("body_pre").weight.sum()
        score = hop1.add(0.5 * hop2, fill_value=0).sort_values(ascending=False)
        mid = score.index.values[:n_mid]
        sens_score = e[e.body_post.isin(mid) & e.body_pre.isin(sensory)].groupby("body_pre").weight.sum()
        sens = sens_score.sort_values(ascending=False).index.values[:n_sens]
        ids = np.concatenate([sens, mid, dn])
        inp = np.zeros(len(ids), bool); inp[: len(sens)] = True
        out = np.zeros(len(ids), bool); out[len(sens) + len(mid):] = True
        return self._build(f"sensorimotor_{len(ids)}", ids, inp, out,
                           {"selection": "sensorimotor", "n_sensory": len(sens), "n_central": len(mid), "n_dn": len(dn)})

    def region(self, cls_names: list[str], n: int = 2000, name: str | None = None, seed: int = 0,
               disjoint_io: bool = False) -> Subnet:
        """Neurons of given annotation classes (e.g. ['Kenyon_Cell','MBON','DAN'] for the mushroom body, ['CX'] for the
        central complex). Keeps the n most connected neurons. Input = the 10% with the most input from outside the set,
        output = the 10% with the most output to outside the set.

        With the default selection the two sets overlap (mushroom body: 76-93% of readout neurons also receive EEG,
        central complex: 44-55%), so part of the signal reaches the readout without crossing the wiring.
        disjoint_io=True picks the outputs first and then the inputs among the remaining neurons."""
        a, e = self.ann, self.edges
        members = set(a.index[a["class"].isin(cls_names)])
        inside = e[e.body_pre.isin(members) & e.body_post.isin(members)]
        deg = inside.groupby("body_pre").weight.sum().add(inside.groupby("body_post").weight.sum(), fill_value=0)
        ids = deg.sort_values(ascending=False).index.values[:n]
        ext_in = e[e.body_post.isin(ids) & ~e.body_pre.isin(ids)].groupby("body_post").weight.sum()
        ext_out = e[e.body_pre.isin(ids) & ~e.body_post.isin(ids)].groupby("body_pre").weight.sum()
        k = max(1, len(ids) // 10)
        out_ids = set(ext_out.reindex(ids).fillna(0).sort_values(ascending=False).index[:k])
        cand_in = [i for i in ids if i not in out_ids] if disjoint_io else ids
        inp_ids = set(ext_in.reindex(cand_in).fillna(0).sort_values(ascending=False).index[:k])
        inp = np.array([i in inp_ids for i in ids]); out = np.array([i in out_ids for i in ids])
        return self._build(name or f"region_{'-'.join(cls_names)}_{len(ids)}", ids, inp, out,
                           {"selection": "region", "classes": cls_names, "disjoint_io": disjoint_io})

    def mb_circuit(self, n_kc: int = 800, n_pn: int = 100, include_dan: bool = False, name: str | None = None) -> Subnet:
        """A feed-forward-first mushroom-body circuit: antennal-lobe projection neurons (ALPNs, the EEG input) ->
        Kenyon cells (sparse expansion) -> MBONs (the readout), with the APL neuron (GABAergic feedback onto KCs)
        and optionally the DANs. PNs = the n_pn ALPNs with the most synapses onto KCs; KCs = the n_kc KCs with the
        most input from those PNs; all MBONs and APLs are kept. Input and output sets are disjoint."""
        a, e = self.ann, self.edges
        kc_all = set(a.index[a["class"] == "Kenyon_Cell"])
        pn_all = set(a.index[a["class"] == "ALPN"])
        pn_kc = e[e.body_pre.isin(pn_all) & e.body_post.isin(kc_all)]
        pn = pn_kc.groupby("body_pre").weight.sum().sort_values(ascending=False).index.values[:n_pn]
        kc = (pn_kc[pn_kc.body_pre.isin(pn)].groupby("body_post").weight.sum().sort_values(ascending=False)
              .index.values[:n_kc])
        apl = a.index[a["type"] == "APL"].values
        mbon = a.index[a["class"] == "MBON"].values
        dan = a.index[a["class"] == "DAN"].values if include_dan else np.array([], dtype=pn.dtype)
        ids = np.concatenate([pn, kc, apl, dan, mbon])
        inp = np.zeros(len(ids), bool); inp[: len(pn)] = True
        out = np.zeros(len(ids), bool); out[len(ids) - len(mbon):] = True
        return self._build(name or f"mb_circuit_{len(ids)}", ids, inp, out,
                           {"selection": "mb_circuit", "n_pn": len(pn), "n_kc": len(kc), "n_apl": len(apl),
                            "n_dan": len(dan), "n_mbon": len(mbon)})


def cell_groups(sub: Subnet) -> np.ndarray:
    """One label per neuron: the annotation class (Kenyon_Cell, MBON, DAN, ALPN, CX, ...), else the type for
    unclassed neurons with a special role (APL, DPM), else the superclass."""
    m = sub.meta
    lab = m["class"].astype(object).where(m["class"].notna(), None)
    typ = m["type"].astype(object) if "type" in m else pd.Series([None] * len(m))
    lab = lab.where(lab.notna(), typ.where(typ.isin(["APL", "DPM"]), None))
    lab = lab.where(lab.notna(), m["superclass"].astype(object))
    return lab.fillna("unknown").astype(str).values


def drop_isolated(sub: Subnet) -> Subnet:
    """Remove neurons with neither inputs nor outputs inside the subnet (keeps input/output labels consistent)."""
    W = sub.W
    deg = np.asarray((W != 0).sum(0)).ravel() + np.asarray((W != 0).sum(1)).ravel()
    keep = np.flatnonzero(deg > 0)
    remap = -np.ones(sub.n, int); remap[keep] = np.arange(len(keep))
    inp = remap[sub.input_idx]; out = remap[sub.output_idx]
    return Subnet(sub.name, sub.body_ids[keep], W[keep][:, keep].tocsr(), sub.meta.iloc[keep].reset_index(drop=True),
                  inp[inp >= 0], out[out >= 0], {**sub.info, "n": len(keep), "dropped_isolated": int(sub.n - len(keep))})
