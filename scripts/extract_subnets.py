"""Extract the connectome subnets used in the experiments and save them to data/subnets/.

Usage: python scripts/extract_subnets.py --data-dir /path/to/malecns-v1.0 [--sizes 500 1000 2000]
"""
import argparse
import json
from pathlib import Path

from flyres.connectome import Connectome, drop_isolated

p = argparse.ArgumentParser()
p.add_argument("--data-dir", required=True)
p.add_argument("--out", default="data/subnets")
p.add_argument("--sizes", type=int, nargs="+", default=[500, 1000, 2000])
p.add_argument("--min-weight", type=int, default=5)
p.add_argument("--mechanism", action="store_true",
               help="experiment 7 subnets only: mushroom body / central complex with disjoint input and readout "
                    "neurons (*_dio_<n>) and the PN->KC->MBON circuit with APL (mb_circuit_<n>)")
a = p.parse_args()
out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
C = Connectome(a.data_dir, min_weight=a.min_weight)
print("edges after threshold:", len(C.edges))
summary = {}
for n in a.sizes:
    if a.mechanism:
        n_pn = n // 10
        subs = [C.region(["Kenyon_Cell", "MBON", "DAN"], n, name=f"mushroom_body_dio_{n}", disjoint_io=True),
                C.region(["CX"], n, name=f"central_complex_dio_{n}", disjoint_io=True),
                C.mb_circuit(n_kc=n - n_pn - 100, n_pn=n_pn, name=f"mb_circuit_{n}")]
    else:
        subs = [C.sensorimotor(n),
                C.region(["Kenyon_Cell", "MBON", "DAN"], n, name=f"mushroom_body_{n}"),
                C.region(["CX"], n, name=f"central_complex_{n}")]
    for s in subs:
        s = drop_isolated(s)
        s.save(out / s.name)
        s.info.update(n_input=len(s.input_idx), n_output=len(s.output_idx), density=s.W.nnz / s.n ** 2)
        summary[s.name] = s.info
        print(s.name, json.dumps(s.info))
(out / ("summary_mechanism.json" if a.mechanism else "summary.json")).write_text(json.dumps(summary, indent=2))
