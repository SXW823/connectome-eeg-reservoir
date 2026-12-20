"""Find a readout setting where recurrence matters: compare wirings (incl. no_recurrence) across readout
(all neurons / output neurons only) x feature (time windows / final state). Clean test set only.

  python scripts/probe_recurrence.py --subjects 1 3 8 --subnet data/subnets/sensorimotor_1000 --out results/probe.csv
"""
import argparse
import itertools
import time

import pandas as pd

from flyres.connectome import Subnet
from flyres.decoder import ReservoirDecoder, tune
from flyres.eeg import CSPProjector, Standardizer, band_envelopes, load_bci2a
from flyres.nulls import make_wiring

p = argparse.ArgumentParser()
p.add_argument("--subjects", type=int, nargs="+", default=[1, 3, 8])
p.add_argument("--subnet", required=True)
p.add_argument("--wirings", nargs="+", default=["connectome", "degree_preserving", "erdos_renyi", "no_recurrence"])
p.add_argument("--seed", type=int, default=0)
p.add_argument("--out", required=True)
a = p.parse_args()
sub = Subnet.load(a.subnet)
rows = []
for s in a.subjects:
    X, y, sess, _ = load_bci2a(s)
    tr = sess == sess.min()
    proj = CSPProjector().fit(X[tr], y[tr])
    F = band_envelopes(proj.transform(X))
    st = Standardizer().fit(F[tr])
    Ftr, Fte = st.transform(F[tr]), st.transform(F[~tr])
    for readout, feature, w in itertools.product(["all", "output"], ["windows", "final"], a.wirings):
        t0 = time.time()
        W = make_wiring(w, sub.W, seed=a.seed)
        cfg, grid = tune(W, sub.input_idx, sub.output_idx, Ftr, y[tr], readout=readout, feature=feature, seed=a.seed)
        acc = ReservoirDecoder(W, sub.input_idx, sub.output_idx, Ftr.shape[-1], cfg, seed=a.seed).fit(Ftr, y[tr]).score(Fte, y[~tr])
        rows.append(dict(subject=s, readout=readout, feature=feature, wiring=w, acc=acc, rho=cfg.rho, leak=cfg.leak,
                         input_scale=cfg.input_scale, cv_best=max(r["cv_acc"] for r in grid)))
        print(s, readout, feature, w, round(acc, 3), cfg.rho, cfg.leak, f"{time.time()-t0:.0f}s", flush=True)
        pd.DataFrame(rows).to_csv(a.out, index=False)
d = pd.DataFrame(rows)
print(d.pivot_table(index=["readout", "feature"], columns="wiring", values="acc").round(3).to_string())
