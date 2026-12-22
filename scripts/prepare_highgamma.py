"""Download and epoch the High-Gamma Dataset, then apply the decodability gate of docs/exp12_protocol.md. No test trial is decoded here.

  python scripts/prepare_highgamma.py [--subjects 1 14] [--keep-edf]
  python scripts/prepare_highgamma.py --gate configs/exp12_gate.csv        # once all subjects are prepared, before any run

The gate is the 5-fold cross-validated accuracy of CSP+LDA inside the training part. It involves no reservoir and no wiring.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score

from flyres.baselines import csp_lda
from flyres.eeg import load_highgamma

GATE = (0.40, 0.95)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 15)))
    p.add_argument("--root", default="data/highgamma")
    p.add_argument("--keep-edf", action="store_true")
    p.add_argument("--gate", help="write the gate decision for the given subjects to this file")
    a = p.parse_args()
    rows = []
    for s in a.subjects:
        X, y, sess, classes = load_highgamma(s, a.root)
        n = {k: np.bincount(y[sess == k], minlength=4).tolist() for k in sorted(set(sess))}
        assert set(n) == {"0", "1"} and np.isfinite(X).all() and min(min(v) for v in n.values()) >= 20, (s, n)
        print(f"subject {s}: X {X.shape}, trials per class {classes} by part {n}, flat channels {int((X.std(-1) == 0).any(0).sum())}, "
              f"largest value {np.abs(X).max() * 1e6:.0f} uV", flush=True)
        if a.gate:
            tr = sess == "0"
            acc = cross_val_score(csp_lda(), X[tr], y[tr], cv=StratifiedKFold(5, shuffle=True, random_state=0)).mean()
            rows.append(dict(subject=s, n_train=int(tr.sum()), csp_lda_train_cv=round(acc, 4), included=bool(GATE[0] <= acc <= GATE[1])))
            print("  gate:", rows[-1], flush=True)
        if not a.keep_edf:
            (Path(a.root) / f"{s}.edf").unlink(missing_ok=True)
    if a.gate:
        assert len(rows) == 14, "the gate file needs all 14 subjects"
        pd.DataFrame(rows).to_csv(a.gate, index=False)
        print("included:", sum(r["included"] for r in rows), "of", len(rows))
