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


def reciprocity_preserving(W: sp.spmatrix, seed: int = 0, swaps_per_edge: int = 10) -> sp.csr_matrix:
    """Degree-preserving rewiring that also keeps the number of reciprocal (bidirectional) pairs.

    Unidirectional edges are swapped as in `degree_preserving`, but a swap may not create a reciprocal pair.
    Reciprocal pairs are swapped as whole dyads: {a<->b, c<->d} becomes {a<->d, c<->b}. Both moves keep every
    neuron's in- and out-degree, keep each edge's weight with its presynaptic neuron, and forbid self-loops and
    duplicate edges. So the null matches the connectome in degrees and reciprocity, but not in which neurons
    are paired or in longer-range structure (paths from input to output, modules).
    """
    rng = np.random.default_rng(seed)
    post, pre, w, shape = _coo(W)
    m = len(w)
    existing = set(zip(post.tolist(), pre.tolist()))  # (post, pre)
    recip = np.array([(j, i) in existing and i != j for i, j in zip(post, pre)])
    # --- unidirectional edges ---
    uni = np.flatnonzero(~recip)
    done_u = 0
    if len(uni) > 1:
        for a, b in rng.choice(uni, (swaps_per_edge * len(uni), 2)):
            if a == b:
                continue
            i, j, k, l = post[a], pre[a], post[b], pre[b]
            # new edges j->k and l->i; must be new, not self-loops, and not reverse of an existing edge
            if j == k or l == i or (k, j) in existing or (i, l) in existing or (j, k) in existing or (l, i) in existing:
                continue
            existing.discard((i, j)); existing.discard((k, l))
            existing.add((k, j)); existing.add((i, l))
            post[a], post[b] = k, i
            done_u += 1
    # --- reciprocal dyads: index each dyad by its two edge indices ---
    idx = {(int(i), int(j)): e for e, (i, j) in enumerate(zip(post, pre))}
    dyads = []
    seen = set()
    for e in np.flatnonzero(recip):
        i, j = int(post[e]), int(pre[e])
        key = (min(i, j), max(i, j))
        if key not in seen:
            seen.add(key)
            dyads.append([e, idx[(j, i)]])  # e: j->i, partner: i->j
    dyads = np.array(dyads, int).reshape(-1, 2)
    done_r = 0
    if len(dyads) > 1:
        for x, y, flip in zip(rng.integers(0, len(dyads), swaps_per_edge * len(dyads)),
                              rng.integers(0, len(dyads), swaps_per_edge * len(dyads)),
                              rng.random(swaps_per_edge * len(dyads)) < 0.5):
            if x == y:
                continue
            e1, f1 = dyads[x]  # e1: b->a (post a, pre b), f1: a->b (post b, pre a)
            e2, f2 = dyads[y]
            if flip:
                e2, f2 = f2, e2
            a, b = post[e1], pre[e1]
            c, d = post[e2], pre[e2]
            # {a<->b, c<->d} -> {a<->d, c<->b}
            if len({a, b, c, d}) < 4 or (a, d) in existing or (d, a) in existing or (c, b) in existing or (b, c) in existing:
                continue
            for edge in [(a, b), (b, a), (c, d), (d, c)]:
                existing.discard(edge)
            for edge in [(a, d), (d, a), (c, b), (b, c)]:
                existing.add(edge)
            # e1: pre b -> now post c (b->c); f1: pre a -> post d (a->d); e2: pre d -> post a; f2: pre c -> post b
            post[e1], post[f1], post[e2], post[f2] = c, d, a, b
            dyads[x] = [e2, f1]  # a<->d: d->a is e2, a->d is f1
            dyads[y] = [e1, f2]  # c<->b: b->c is e1, c->b is f2
            done_r += 1
    out = sp.csr_matrix((w, (post, pre)), shape=shape)
    out.sort_indices()
    out.swaps_done = (done_u, done_r)  # type: ignore[attr-defined]
    return out


def no_recurrence(W: sp.spmatrix, seed: int = 0) -> sp.csr_matrix:
    return sp.csr_matrix(W.shape)


def block_rewire(W: sp.spmatrix, seed: int = 0, groups=None, pre_group: str = "ALPN", post_group: str = "Kenyon_Cell",
                 swaps_per_edge: int = 10) -> sp.csr_matrix:
    """Degree-preserving swaps restricted to the edges from `pre_group` to `post_group` (default PN -> KC); every
    other edge stays where it is. Each KC keeps its number of PN inputs ("claws") and each PN its number of KC
    targets, but which PN feeds which KC becomes random: the classic random-expansion null of the mushroom body
    (Caron et al. 2013 found PN->KC wiring close to random, so this is a test of that, not an assumption)."""
    if groups is None:
        raise ValueError("block_rewire needs the neuron groups (connectome.cell_groups)")
    rng = np.random.default_rng(seed)
    post, pre, w, shape = _coo(W)
    g = np.asarray(groups)
    blk = np.flatnonzero((g[pre] == pre_group) & (g[post] == post_group))
    existing = set(zip(post.tolist(), pre.tolist()))
    done = 0
    if len(blk) > 1:
        for a, b in rng.choice(blk, (swaps_per_edge * len(blk), 2)):
            if a == b:
                continue
            i, j, k, l = post[a], pre[a], post[b], pre[b]
            if (k, j) in existing or (i, l) in existing:
                continue
            existing.discard((i, j)); existing.discard((k, l))
            existing.add((k, j)); existing.add((i, l))
            post[a], post[b] = k, i
            done += 1
    out = sp.csr_matrix((w, (post, pre)), shape=shape)
    out.sort_indices()
    out.swaps_done = done  # type: ignore[attr-defined]
    return out


def remove_group(W: sp.spmatrix, seed: int = 0, groups=None, group: str = "APL") -> sp.csr_matrix:
    """Delete every synapse to and from one group (default the APL neuron); the neurons stay as silent nodes."""
    if groups is None:
        raise ValueError("remove_group needs the neuron groups (connectome.cell_groups)")
    keep = (np.asarray(groups) != group).astype(float)
    D = sp.diags(keep)
    out = (D @ sp.csr_matrix(W) @ D).tocsr()
    out.eliminate_zeros()
    return out


NULLS = {
    "connectome": lambda W, seed=0: sp.csr_matrix(W),
    "degree_preserving": degree_preserving,
    "reciprocity_preserving": reciprocity_preserving,
    "shuffled_weights": shuffle_weights,
    "erdos_renyi": erdos_renyi,
    "no_recurrence": no_recurrence,
    "pn_kc_random": block_rewire,
    "no_apl": remove_group,
}
GROUP_NULLS = {"pn_kc_random", "no_apl"}


def make_wiring(kind: str, W: sp.spmatrix, seed: int = 0, groups=None) -> sp.csr_matrix:
    """groups (one label per neuron, see connectome.cell_groups) is needed only by the circuit nulls."""
    if kind not in NULLS:
        raise KeyError(f"unknown wiring {kind!r}; choose from {list(NULLS)}")
    if kind in GROUP_NULLS:
        return NULLS[kind](W, seed=seed, groups=groups)
    return NULLS[kind](W, seed=seed)
