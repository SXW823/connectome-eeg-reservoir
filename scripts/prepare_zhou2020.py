"""Download and epoch the replication data set (first two sessions of 20 subjects). Prints trial counts only.

  python scripts/prepare_zhou2020.py [--subjects 1 13] [--keep-zip]
"""
import argparse
from pathlib import Path

import numpy as np

from flyres.eeg import load_zhou2020

p = argparse.ArgumentParser()
p.add_argument("--subjects", type=int, nargs="+", default=list(range(1, 21)))
p.add_argument("--root", default="data/zhou2020")
p.add_argument("--keep-zip", action="store_true")
a = p.parse_args()
for s in a.subjects:
    X, y, sess, classes = load_zhou2020(s, a.root)
    n = {k: np.bincount(y[sess == k], minlength=4).tolist() for k in sorted(set(sess))}
    assert set(n) == {"0", "1"} and np.isfinite(X).all() and min(min(v) for v in n.values()) >= 20, (s, n)
    print(f"subject {s}: X {X.shape}, trials per class {classes} by session {n}, flat channels {int((X.std(-1) == 0).any(0).sum())}",
          flush=True)
    if not a.keep_zip:
        (Path(a.root) / f"S{s:02d}.zip").unlink(missing_ok=True)
