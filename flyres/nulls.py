"""Null-model wirings matched to a connectome subnet.

All nulls keep the number of neurons and edges. Signs stay attached to the presynaptic neuron (Dale's law)
wherever the null keeps neuron identity.
"""
from __future__ import annotations

import numpy as np
import scipy.sparse as sp


def _coo(W: sp.spmatrix):
    W = sp.coo_matrix(W)
    return W.row.copy(), W.col.copy(), W.data.copy(), W.shape


def degree_preserving(W: sp.spmatrix, seed: int = 0, swaps_per_edge: int = 10) -> sp.csr_matrix:
    """Directed double-edge swaps: (j->i, l->k) becomes (j->k, l->i).

    Preserves every neuron's in-degree and out-degree, keeps each edge's weight with its presynaptic neuron,
    and forbids self-loops and duplicate edges.
    """
    rng = np.random.default_rng(seed)
    post, pre, w, shape = _coo(W)
    m = len(w)
    existing = set(zip(post.tolist(), pre.tolist()))
    n_try = swaps_per_edge * m
    a_idx = rng.integers(0, m, n_try)
    b_idx = rng.integers(0, m, n_try)
    done = 0
    for a, b in zip(a_idx, b_idx):
        if a == b:
            continue
        i, j, k, l = post[a], pre[a], post[b], pre[b]
        # new edges: j->k (post k, pre j) and l->i (post i, pre l)
        if j == k or l == i or (k, j) in existing or (i, l) in existing:
            continue
        existing.discard((i, j)); existing.discard((k, l))
        existing.add((k, j)); existing.add((i, l))
        post[a], post[b] = k, i
        done += 1
    out = sp.csr_matrix((w, (post, pre)), shape=shape)
    out.sort_indices()
    out.swaps_done = done  # type: ignore[attr-defined]
    return out


def shuffle_weights(W: sp.spmatrix, seed: int = 0) -> sp.csr_matrix:
    """Same edges, synapse-count magnitudes permuted across edges; each edge keeps its sign."""
    rng = np.random.default_rng(seed)
    post, pre, w, shape = _coo(W)
    mag = np.abs(w)[rng.permutation(len(w))]
    return sp.csr_matrix((np.sign(w) * mag, (post, pre)), shape=shape)


def erdos_renyi(W: sp.spmatrix, seed: int = 0) -> sp.csr_matrix:
    """Random directed graph with the same number of edges (no self-loops). Magnitudes are drawn from the
    connectome's magnitudes; signs are assigned per presynaptic neuron with the same inhibitory-neuron fraction."""
    rng = np.random.default_rng(seed)
    post, pre, w, (n, _) = _coo(W)
    m = len(w)
    flat = set()
    while len(flat) < m:
        cand = rng.integers(0, n * n, 2 * (m - len(flat)))
        for c in cand:
            if c // n != c % n:
                flat.add(int(c))
                if len(flat) == m:
                    break
    flat = np.fromiter(flat, int, m)
    rows, cols = flat // n, flat % n
    # inhibitory fraction among presynaptic neurons
    pre_sign = {}
    for p, s in zip(pre, np.sign(w)):
        pre_sign[p] = s
    frac_inh = np.mean([s < 0 for s in pre_sign.values()]) if pre_sign else 0.0
    neuron_sign = np.where(rng.random(n) < frac_inh, -1.0, 1.0)
    mag = rng.choice(np.abs(w), m, replace=True)
    return sp.csr_matrix((neuron_sign[cols] * mag, (rows, cols)), shape=(n, n))


def no_recurrence(W: sp.spmatrix, seed: int = 0) -> sp.csr_matrix:
    return sp.csr_matrix(W.shape)


NULLS = {
    "connectome": lambda W, seed=0: sp.csr_matrix(W),
    "degree_preserving": degree_preserving,
    "shuffled_weights": shuffle_weights,
    "erdos_renyi": erdos_renyi,
    "no_recurrence": no_recurrence,
}


def make_wiring(kind: str, W: sp.spmatrix, seed: int = 0) -> sp.csr_matrix:
    if kind not in NULLS:
        raise KeyError(f"unknown wiring {kind!r}; choose from {list(NULLS)}")
    return NULLS[kind](W, seed=seed)
