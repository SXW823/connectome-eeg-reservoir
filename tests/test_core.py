import numpy as np
import pytest
import scipy.sparse as sp

from flyres import nulls
from flyres.esn import Reservoir, spectral_radius
from flyres.eeg import band_envelopes, synthetic_mi, add_gaussian_noise, drop_channels, Standardizer
from flyres.decoder import ReservoirDecoder, ReservoirConfig, tune


def toy_W(n=200, p=0.05, seed=0):
    rng = np.random.default_rng(seed)
    W = sp.random(n, n, density=p, random_state=seed, data_rvs=lambda k: rng.integers(5, 50, k).astype(float)).tolil()
    W.setdiag(0)
    W = W.tocsr(); W.eliminate_zeros()
    sign = np.where(rng.random(n) < 0.3, -1.0, 1.0)
    return sp.csr_matrix(W.multiply(sign[None, :]))


def degrees(W):
    B = (W != 0).astype(int)
    return np.asarray(B.sum(1)).ravel(), np.asarray(B.sum(0)).ravel()


def test_degree_preserving_keeps_degrees_and_signs():
    W = toy_W()
    R = nulls.degree_preserving(W, seed=1)
    assert R.nnz == W.nnz
    assert all((a == b).all() for a, b in zip(degrees(W), degrees(R)))
    assert R.diagonal().sum() == 0
    # each presynaptic column keeps its sign
    for j in range(W.shape[0]):
        s1 = np.sign(W[:, j].data); s2 = np.sign(R[:, j].data)
        if len(s1):
            assert set(s1) == set(s2)
    assert R.swaps_done > W.nnz  # actually rewired
    assert (abs(R - W) > 0).nnz > 0.5 * W.nnz


def test_other_nulls_match_size():
    W = toy_W()
    for k in ["shuffled_weights", "erdos_renyi"]:
        R = nulls.make_wiring(k, W, seed=2)
        assert R.shape == W.shape and R.nnz == W.nnz
    S = nulls.shuffle_weights(W)
    assert ((S != 0) != (W != 0)).nnz == 0
    assert nulls.no_recurrence(W).nnz == 0


def test_reservoir_normalises_spectral_radius():
    W = toy_W()
    res = Reservoir(W, np.arange(20), 4, rho=0.9)
    assert abs(spectral_radius(res.W) - 1.0) < 1e-6
    out = res.run(np.random.default_rng(0).standard_normal((3, 50, 4)))
    assert out.shape == (3, 50, 200) and np.isfinite(out).all()


def test_pipeline_learns_synthetic_mi():
    X, y = synthetic_mi(n_trials=160, snr=1.0, seed=0)
    F = band_envelopes(X)
    assert F.shape == (160, 750 // 10, 44)
    st = Standardizer().fit(F[:120])
    Ftr, Fte = st.transform(F[:120]), st.transform(F[120:])
    W = toy_W(n=300)
    cfg, rows = tune(W, np.arange(30), np.arange(270, 300), Ftr, y[:120],
                     grid={"rho": [0.9], "leak": [0.3], "input_scale": [1.0]}, n_splits=3)
    acc = ReservoirDecoder(W, np.arange(30), np.arange(270, 300), 44, cfg).fit(Ftr, y[:120]).score(Fte, y[120:])
    assert acc > 0.5, acc  # chance = 0.25


def test_corruptions():
    X, _ = synthetic_mi(n_trials=8)
    Xn = add_gaussian_noise(X, 0.0)
    assert np.allclose(((Xn - X) ** 2).mean(), (X ** 2).mean(), rtol=0.1)
    Xd = drop_channels(X, 0.25)
    assert (np.abs(Xd).sum((0, 2)) == 0).sum() == round(0.25 * 22)


def test_arm_reaches_targets():
    from flyres.arm import evaluate_reaching
    y = np.array([0, 1, 2, 3])
    perfect = np.eye(4) * 20
    r = evaluate_reaching(perfect, y)
    assert r["reach_success"] == 1.0, r
    wrong = np.roll(np.eye(4), 1, axis=1) * 20
    assert evaluate_reaching(wrong, y)["reach_success"] == 0.0


def test_surrogate_noise_snr_and_final_features():
    from flyres.eeg import add_surrogate_noise
    from flyres.esn import state_features
    X, _ = synthetic_mi(n_trials=16)
    N = add_surrogate_noise(X, 0.0) - X
    assert np.isclose((N ** 2).mean(), (X ** 2).mean(), rtol=0.3)
    S = np.random.default_rng(0).standard_normal((2, 100, 5))
    assert state_features(S, mode="final").shape == (2, 5)


def test_fro_norm_gives_same_gain_to_weight_preserving_nulls():
    W = toy_W()
    R = nulls.degree_preserving(W, seed=1)
    a = Reservoir(W, np.arange(10), 3, norm="fro")
    b = Reservoir(R, np.arange(10), 3, norm="fro")
    # same weight multiset -> identical total synaptic energy after scaling
    assert np.isclose((a.W.data ** 2).sum(), (b.W.data ** 2).sum())
    assert np.isclose((a.W.data ** 2).sum(), a.n)
    r = Reservoir(W, np.arange(10), 3, norm="radius")
    assert np.isclose(r.unit_radius, 1.0) and a.unit_radius > 0


def _reciprocity(W):
    B = (W != 0).astype(int)
    return int(B.multiply(B.T).sum())


def test_reciprocity_preserving_keeps_degrees_reciprocity_and_signs():
    W = toy_W(p=0.08)
    B = (W != 0).astype(int).tolil()
    # plant extra reciprocal pairs so both move types run
    rng = np.random.default_rng(3)
    W = W.tolil()
    for _ in range(150):
        i, j = rng.integers(0, W.shape[0], 2)
        if i != j and W[i, j] != 0 and W[j, i] == 0:
            W[j, i] = 10.0 * (1 if W[:, i].sum() >= 0 else -1)
    W = sp.csr_matrix(W)
    R = nulls.reciprocity_preserving(W, seed=2)
    assert R.nnz == W.nnz and R.diagonal().sum() == 0
    assert all((a == b).all() for a, b in zip(degrees(W), degrees(R)))
    assert _reciprocity(R) == _reciprocity(W) > 0
    assert all(d > 0 for d in R.swaps_done)
    assert (abs(R - W) > 0).nnz > 0.5 * W.nnz
    # weight multiset per presynaptic neuron is unchanged
    for j in range(W.shape[0]):
        assert sorted(W[:, j].data) == sorted(R[:, j].data)


def test_block_rewire_only_moves_pn_kc_edges():
    W = toy_W(n=120, p=0.08)
    groups = np.array(["ALPN"] * 20 + ["Kenyon_Cell"] * 80 + ["MBON"] * 20)
    R = nulls.make_wiring("pn_kc_random", W, seed=3, groups=groups)
    pn, kc = groups == "ALPN", groups == "Kenyon_Cell"
    blk = np.ix_(kc, pn)
    rest = np.ones(W.shape, bool); rest[blk] = False
    Wd, Rd = W.toarray(), R.toarray()
    assert np.array_equal(Wd[rest], Rd[rest])  # everything outside the PN->KC block is untouched
    Bw, Br = (Wd[blk] != 0), (Rd[blk] != 0)
    assert (Bw.sum(0) == Br.sum(0)).all() and (Bw.sum(1) == Br.sum(1)).all()  # PN out-, KC in-degree kept
    assert (Bw != Br).any()


def test_remove_group_and_kwta():
    W = toy_W(n=60)
    groups = np.array(["APL"] * 2 + ["Kenyon_Cell"] * 58)
    R = nulls.make_wiring("no_apl", W, groups=groups).toarray()
    assert not R[:2].any() and not R[:, :2].any() and np.array_equal(R[2:, 2:], W.toarray()[2:, 2:])
    kc = np.arange(2, 60)
    res = Reservoir(W, np.arange(10), 3, kwta_idx=kc, kwta_frac=0.1)
    S = res.run(np.random.default_rng(0).standard_normal((4, 20, 3)))
    k = res.kwta_k
    assert ((S[:, :, kc] != 0).sum(-1) <= k).all()


def _planted_core(n=200, p=0.05, k=20, seed=0):
    """Random signed graph whose first k neurons form a dense block."""
    rng = np.random.default_rng(seed)
    A = rng.random((n, n)) < p
    A[:k, :k] |= rng.random((k, k)) < 0.7
    np.fill_diagonal(A, False)
    sign = np.where(rng.random(n) < 0.3, -1.0, 1.0)
    return sp.csr_matrix(A * rng.integers(5, 50, (n, n)) * sign[None])


def test_core_manipulations():
    W = _planted_core()
    core = nulls.leading_core(W)
    assert core[:20].sum() >= 15 and core.sum() == 20
    io = (np.arange(15, 40), np.arange(180, 200))
    R = {k: nulls.make_wiring(k, W, seed=1, io=io) for k in
         ["core_shuffled", "core_kept", "core_dissolved", "sham_rewired", "core_removed", "degree_preserving"]}
    B = {k: (v != 0).toarray() for k, v in dict(R, connectome=W).items()}
    cc = np.ix_(core, core)
    for k in ["core_shuffled", "core_kept", "core_dissolved", "sham_rewired"]:
        assert all((a == b).all() for a, b in zip(degrees(W), degrees(R[k]))), k
        assert R[k].diagonal().sum() == 0 and R[k].nnz == W.nnz
        for j in range(W.shape[0]):
            assert sorted(W[:, j].data) == sorted(R[k][:, j].data)
    outside = np.ones(W.shape, bool); outside[cc] = False
    Wd = W.toarray()
    # shuffled: only the block changes; kept and sham: the block is untouched; removed: only the block is deleted
    assert np.array_equal(R["core_shuffled"].toarray()[outside], Wd[outside]) and (B["core_shuffled"] != B["connectome"]).any()
    for k in ["core_kept", "sham_rewired"]:
        assert np.array_equal(R[k].toarray()[cc], Wd[cc]) and (B[k] != B["connectome"]).any()
    assert not B["core_removed"][cc].any() and np.array_equal(R["core_removed"].toarray()[outside], Wd[outside])
    # dissolved: the block is as dense as in the degree-preserving null, with the same dose as the sham
    assert B["core_dissolved"][cc].sum() == B["degree_preserving"][cc].sum() < B["connectome"][cc].sum()
    assert R["core_dissolved"].swaps_done == R["sham_rewired"].swaps_done > 0
    # neither adds or removes a direct input -> readout synapse
    d = np.ix_(io[1], io[0])
    for k in ["core_dissolved", "sham_rewired"]:
        assert np.array_equal(B[k][d], B["connectome"][d])
    x5 = nulls.make_wiring("core_dissolved_x5", W, seed=1, io=io)
    assert x5.swaps_done >= R["core_dissolved"].swaps_done


def _layered(n_layers=5, k=40, seed=0):
    """Signed graph in which activity can only move one layer at a time, so input -> readout takes n_layers - 1 hops."""
    rng = np.random.default_rng(seed)
    n = n_layers * k
    layer = np.repeat(np.arange(n_layers), k)
    A = (rng.random((n, n)) < 0.15) & (np.abs(layer[:, None] - layer[None]) <= 1)
    np.fill_diagonal(A, False)
    sign = np.where(rng.random(n) < 0.3, -1.0, 1.0)
    return sp.csr_matrix(A * rng.integers(5, 50, (n, n)) * sign[None]), (np.arange(20), np.arange(n - 20, n))


def test_path_length_wirings():
    W, io = _layered()
    hops = lambda M: nulls.hop_matrix(M, io[0])[io[1]].mean()
    from scipy.sparse.csgraph import shortest_path
    D = shortest_path(sp.csr_matrix(W != 0).astype(float).T.tocsr(), indices=io[0], unweighted=True)
    assert np.array_equal(nulls.hop_matrix(W, io[0]), D.T.astype(np.float32))
    R = {k: nulls.make_wiring(k, W, seed=1, io=io) for k in
         ["hops_fixed", "hops_free", "hops_short", "hops_short_sham", "degree_preserving"]}
    for k, M in R.items():
        assert all((a == b).all() for a, b in zip(degrees(W), degrees(M))), k
        assert M.nnz == W.nnz and M.diagonal().sum() == 0
        for j in range(W.shape[0]):
            assert sorted(W[:, j].data) == sorted(M[:, j].data)
    moved = {k: 1 - (M != 0).multiply(W != 0).sum() / W.nnz for k, M in R.items()}
    h0, h = hops(W), {k: hops(M) for k, M in R.items()}
    assert abs(moved["hops_free"] - moved["hops_fixed"]) < 0.02 and moved["hops_fixed"] > 0.1
    assert abs(h["hops_fixed"] - h0) < 0.25 * (h0 - h["degree_preserving"]) and h["hops_free"] < h["hops_fixed"] - 0.5
    assert moved["hops_short"] < 0.05 and moved["hops_short_sham"] < 0.05
    assert h["hops_short"] < h["hops_short_sham"] - 0.5


def test_weight_and_direct_wirings():
    W, io = _layered()
    B = (W != 0).toarray()
    mk = lambda k: nulls.make_wiring(k, W, seed=1, io=io)
    A = np.abs(W.toarray())
    for k, axis in [("weights_pre", 0), ("weights_post", 1)]:
        M = mk(k).toarray()
        assert np.array_equal(np.sign(M), np.sign(W.toarray())) and (np.abs(M) != A).any()
        assert np.array_equal(np.sort(np.abs(M), axis=axis), np.sort(A, axis=axis))  # multiset kept per neuron
        assert not np.allclose(np.abs(M).sum(1 - axis), A.sum(1 - axis))  # the other marginal is not
    F = mk("flat"); D = mk("degree_preserving_flat")
    assert np.array_equal((F != 0).toarray(), B) and np.unique(np.abs(F.data)).size == 1
    assert (D != 0).toarray().sum() == B.sum() and not np.array_equal((D != 0).toarray(), B)
    S = mk("direct_short"); d = np.ix_(io[1], io[0])
    assert all((a == b).all() for a, b in zip(degrees(W), degrees(S)))
    assert (S != 0).toarray()[d].sum() == B[d].sum() + S.swaps_done and S.swaps_done > 0
    H = mk("hops_short_shuffled")
    assert np.array_equal((H != 0).toarray(), (mk("hops_short") != 0).toarray())


def test_zhou2020_epochs(tmp_path):
    """Synthetic archive in the published layout: two of three sessions are used, trials land in the right class."""
    import io
    import zipfile
    from flyres.eeg import ZHOU_CODES, load_zhou2020
    rng = np.random.default_rng(0)
    codes = list(ZHOU_CODES) * 3
    with zipfile.ZipFile(tmp_path / "S13.zip", "w") as z:
        for sess in ["d1", "d2", "d3"]:
            for run in range(2):
                sig = rng.standard_normal((500 * (6 * len(codes) + 4), 29)) * 10
                marks = np.array([[500 * (1 + 6 * i), c] for i, c in enumerate(codes)])
                buf = io.BytesIO(); np.savez(buf, signal=sig, MarkOnSignal=marks, SampleRate=np.array([500]))
                z.writestr(f"S13/{sess}/r{run}.npz", buf.getvalue())
    X, y, sess, classes = load_zhou2020(13, tmp_path)
    assert X.shape[:2] == (48, 26) and abs(X.shape[2] - 751) <= 1 and np.abs(X).max() < 1e-3
    assert classes[y[1]] == "left_hand" and np.bincount(y).tolist() == [12] * 4 and sorted(set(sess)) == ["0", "1"]


def test_highgamma_epochs(tmp_path):
    """Synthetic EDF in the published layout: training trials come first in time, testing trials last, labels stay aligned."""
    import mne
    from flyres.eeg import HGD_CLASSES, HGD_SENSORS, load_highgamma
    pytest.importorskip("edfio")
    rng = np.random.default_rng(0)
    order = [HGD_CLASSES[i] for i in rng.permutation(np.arange(41) % 4)]
    raw = mne.io.RawArray(rng.standard_normal((46, 500 * (7 * len(order) + 6))) * 1e-5,
                          mne.create_info(["EEG Fp1"] + [f"EEG {c}" for c in HGD_SENSORS] + ["EOG EOGh"], 500, "eeg"), verbose="ERROR")
    raw.set_annotations(mne.Annotations([2 + 7 * i for i in range(len(order))], 4.0, order))
    mne.export.export_raw(tmp_path / "3.edf", raw, verbose="ERROR")
    X, y, sess, classes = load_highgamma(3, tmp_path)
    assert X.shape[:2] == (40, 44) and abs(X.shape[2] - 751) <= 1 and np.abs(X).max() < 1e-3
    assert [classes[i] for i in y] == order[:20] + order[-20:] and sess.tolist() == ["0"] * 20 + ["1"] * 20


def test_glutamate_sign_variant_and_exp13_verdict():
    import sys
    from pathlib import Path
    import pandas as pd
    import scipy.sparse as sp
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    from analyze_exp13 import verdict
    from make_sign_variant import glutamate_excitatory
    from flyres.connectome import Subnet
    W = sp.csr_matrix(np.array([[0, -2.0, 3], [-1, 0, 0], [0, -4, 0]]))  # columns are presynaptic: 0 gaba, 1 glutamate, 2 acetylcholine
    s = Subnet("x", np.arange(3), W, pd.DataFrame({"nt": ["gaba", "glutamate", "acetylcholine"], "sign": [-1, -1, 1]}), np.array([0]), np.array([2]))
    g = glutamate_excitatory(s, "y")
    assert (g.W.toarray() == np.array([[0, 2.0, 3], [-1, 0, 0], [0, 4, 0]])).all() and list(g.meta.sign) == [-1, 1, 1]
    assert verdict((.02, .01), (.01, .04)) == "SURVIVES"
    assert verdict((.02, .01), (-.01, .04)).startswith("UNCLEAR")
    assert verdict((.02, .06), (.01, .06)) == "DOES NOT SURVIVE"
