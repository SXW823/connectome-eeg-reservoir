import numpy as np
import pandas as pd

from flyres.eeg import synthetic_mi
from flyres.fewshot import FeaturePipeline, borrowed_config, euclidean_align, features, make_decoder, stratified_draw
from flyres.connectome import Subnet
import scipy.sparse as sp


def toy_W(n=200, p=0.05, seed=0):
    rng = np.random.default_rng(seed)
    W = sp.random(n, n, density=p, random_state=seed, data_rvs=lambda k: rng.integers(5, 50, k).astype(float)).tolil()
    W.setdiag(0)
    W = W.tocsr(); W.eliminate_zeros()
    return sp.csr_matrix(W.multiply(np.where(rng.random(n) < 0.3, -1.0, 1.0)[None, :]))


def test_stratified_draw_is_balanced_and_reproducible():
    y = np.repeat(np.arange(4), 72)
    a = stratified_draw(y, 5, np.random.default_rng([1, 0, 5, 0]))
    b = stratified_draw(y, 5, np.random.default_rng([1, 0, 5, 0]))
    assert (a == b).all() and len(a) == 20 and (np.bincount(y[a]) == 5).all()
    assert len(stratified_draw(y, 100, np.random.default_rng(0))) == len(y)


def test_borrowed_config_ignores_target_subject():
    rows = [dict(subject=s, seed=0, subnet="net", wiring="connectome", rho=0.5, leak=0.1, input_scale=0.3,
                 grid_cv_best=0.5) for s in range(2, 10)]
    rows.append(dict(subject=1, seed=0, subnet="net", wiring="connectome", rho=3.2, leak=0.6, input_scale=1.0,
                     grid_cv_best=0.9))
    t = pd.concat([pd.DataFrame(rows)] * 3)  # the target's own choice would win if it were counted
    t.loc[t.subject == 1, "rho"] = 3.2
    assert borrowed_config(t, "net", "connectome", 1) == dict(rho=0.5, leak=0.1, input_scale=0.3)
    assert borrowed_config(t, "net", "connectome", 2)["rho"] == 0.5


def test_euclidean_alignment_whitens_mean_covariance():
    X, _ = synthetic_mi(n_trials=40, n_samples=250)
    Z = euclidean_align(X * np.linspace(1, 5, X.shape[1])[None, :, None])
    C = np.einsum("nct,ndt->cd", Z, Z) / (Z.shape[0] * Z.shape[2])
    assert np.allclose(C, np.eye(X.shape[1]), atol=1e-6)


def test_feature_pipeline_and_chunked_features():
    X, y = synthetic_mi(n_trials=80, n_samples=250)
    W = toy_W(n=120)
    sub = Subnet("toy", np.arange(120), W, pd.DataFrame(), np.arange(12), np.arange(100, 120))
    for inp, n_in in [("csp", 16), ("envelope", 44)]:
        fp = FeaturePipeline(inp).fit(X[:40], y[:40])
        F = fp.transform(X)
        assert F.shape[0] == 80 and F.shape[2] == n_in
        dec = make_decoder(W, sub, n_in, dict(rho=0.9, leak=0.3, input_scale=1.0), "output", "final", "fro", 0)
        assert np.allclose(features(dec, F, chunk=7), dec.features(F), atol=1e-6)
