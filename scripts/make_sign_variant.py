"""Subnets for the glutamate sign sensitivity analysis (experiment 13C): the same neurons, edges, inputs and readouts, with glutamatergic
neurons made excitatory instead of inhibitory.  python scripts/make_sign_variant.py [--dir data/subnets]"""
import argparse
from pathlib import Path

import numpy as np
import scipy.sparse as sp

from flyres.connectome import Subnet

NETS = ["sensorimotor_500", "sensorimotor_1000", "central_complex_500", "central_complex_1000", "central_complex_2000"]


def glutamate_excitatory(sub: Subnet, name: str) -> Subnet:
    glu = (sub.meta.nt == "glutamate").values
    assert (sub.meta.sign.values[glu] == -1).all()
    W = sp.csr_matrix(sub.W @ sp.diags(np.where(glu, -1.0, 1.0)))
    assert (W.data != 0).all() and W.nnz == sub.W.nnz
    meta = sub.meta.assign(sign=np.where(glu, 1, sub.meta.sign))
    return Subnet(name, sub.body_ids, W, meta, sub.input_idx, sub.output_idx)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dir", default="data/subnets")
    a = p.parse_args()
    for n in NETS:
        s = Subnet.load(Path(a.dir) / n)
        g = glutamate_excitatory(s, n.replace("_", "_gluexc_", 1) if n.startswith("sensorimotor") else n.replace("complex_", "complex_gluexc_"))
        g.save(Path(a.dir) / g.name)
        print(g.name, f"glutamatergic neurons {np.mean(s.meta.nt == 'glutamate'):.1%}, inhibitory edges {np.mean(s.W.data < 0):.1%} -> {np.mean(g.W.data < 0):.1%}")
