"""Null-model wirings matched to a connectome subnet.

All nulls keep the number of neurons and edges. Signs stay attached to the presynaptic neuron (Dale's law)
wherever the null keeps neuron identity.
"""
from __future__ import annotations

from functools import partial

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from .esn import spectral_radius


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


def leading_core(W: sp.spmatrix, frac: float = 0.1) -> np.ndarray:
    """Boolean mask of the dense core: the `frac` of neurons with the most mass on the eigenvector of the
    eigenvalue with the largest modulus (same definition as scripts/run_dynamics.py static_stats).
    Always compute it on the connectome and reuse that neuron set for every wiring."""
    n = W.shape[0]
    if n <= 600:
        ev, V = np.linalg.eig(sp.csr_matrix(W).toarray())
    else:  # fixed start vector, so the set is the same in every run
        ev, V = spla.eigs(sp.csr_matrix(W, dtype=np.float64), k=6, which="LM", v0=np.ones(n), maxiter=20000)
    v = np.abs(V[:, np.argmax(np.abs(ev))]) ** 2
    core = np.zeros(n, bool)
    core[np.argsort(-v, kind="stable")[: max(2, int(n * frac))]] = True
    return core


def _swap(post, pre, pairs, existing, allowed, max_done=None, once=False):
    """Try the double-edge swaps (j->i, l->k) -> (j->k, l->i) listed in `pairs`, in place. `allowed(i, j, k, l)`
    can veto a swap; `once` moves every edge at most one time. Returns the number of swaps made."""
    done, used = 0, set()
    for a, b in pairs:
        if max_done is not None and done >= max_done:
            break
        if a == b or (once and (a in used or b in used)):
            continue
        i, j, k, l = post[a], pre[a], post[b], pre[b]
        if i == k or j == l or j == k or l == i or (k, j) in existing or (i, l) in existing or not allowed(i, j, k, l):
            continue
        existing.discard((i, j)); existing.discard((k, l))
        existing.add((k, j)); existing.add((i, l))
        post[a], post[b] = k, i
        if once:
            used.update((a, b))
        done += 1
    return done


def _finish(w, post, pre, shape, done):
    out = sp.csr_matrix((w, (post, pre)), shape=shape)
    out.sort_indices()
    out.swaps_done = done  # type: ignore[attr-defined]
    return out


def core_shuffled(W: sp.spmatrix, seed: int = 0, core=None, swaps_per_edge: int = 10) -> sp.csr_matrix:
    """Rewire only the core->core edges among themselves. The core stays exactly as dense; only who connects to
    whom inside it (and most of its excess reciprocity) is randomised."""
    core = leading_core(W) if core is None else core
    rng = np.random.default_rng(seed)
    post, pre, w, shape = _coo(W)
    cc = np.flatnonzero(core[post] & core[pre])
    ex = set(zip(post.tolist(), pre.tolist()))
    done = _swap(post, pre, rng.choice(cc, (swaps_per_edge * len(cc), 2)), ex, lambda i, j, k, l: True)
    return _finish(w, post, pre, shape, done)


def _edges_within(W, core) -> int:
    return int(sp.csr_matrix(W != 0)[core][:, core].sum())


def _io_veto(io, n):
    """No swap may add or remove a direct input -> readout synapse, so shortcuts are not confounded with the core."""
    if io is None:
        raise ValueError("this wiring needs io=(input_idx, output_idx)")
    inp, out = np.zeros(n, bool), np.zeros(n, bool)
    inp[np.asarray(io[0], int)] = True; out[np.asarray(io[1], int)] = True
    direct = lambda post, pre: out[post] and inp[pre]
    return lambda i, j, k, l: not (direct(i, j) or direct(k, l) or direct(k, j) or direct(i, l))


def core_dissolved(W: sp.spmatrix, seed: int = 0, io=None, rounds: int = 1) -> sp.csr_matrix:
    """Remove the core's excess density and nothing else: a core->core edge and a rest->rest edge are swapped into a
    core->rest and a rest->core edge, until the core holds as many internal edges as in the degree-preserving null
    of the same seed. In- and out-degrees are kept, so all four core/rest block counts then equal that null's,
    and direct input -> readout synapses are left alone.

    rounds > 1 repeats this on the leading core of the matrix obtained so far, because a connectome subnet has
    further dense groups that take over the spectral radius once the first one is gone."""
    rng = np.random.default_rng(seed)
    dp = degree_preserving(W, seed=seed)
    ok = _io_veto(io, W.shape[0])
    M, total, union = sp.csr_matrix(W), 0, np.zeros(W.shape[0], bool)
    for _ in range(rounds):
        core = leading_core(M)
        union |= core
        n_swap = max(0, _edges_within(M, core) - _edges_within(dp, core))
        post, pre, w, shape = _coo(M)
        cc = np.flatnonzero(core[post] & core[pre]); rr = np.flatnonzero(~core[post] & ~core[pre])
        ex = set(zip(post.tolist(), pre.tolist()))
        pairs = np.stack([rng.choice(cc, 60 * len(cc)), rng.choice(rr, 60 * len(cc))], 1)
        done = _swap(post, pre, pairs, ex, ok, max_done=n_swap, once=True)
        if done < n_swap:
            raise RuntimeError(f"core_dissolved made only {done} of {n_swap} swaps")
        total += done
        M = _finish(w, post, pre, shape, total)
    M.cores = union  # type: ignore[attr-defined]
    return M


def sham_rewired(W: sp.spmatrix, seed: int = 0, io=None, rounds: int = 1) -> sp.csr_matrix:
    """Dose control for `core_dissolved` with the same seed and rounds: as many degree-preserving swaps, but only on
    edges outside the core (the union of the cores if rounds > 1) and without changing any core/rest block count."""
    rng = np.random.default_rng(seed)
    ref = core_dissolved(W, seed=seed, io=io, rounds=rounds)
    core, n_swap = ref.cores, ref.swaps_done
    ok = _io_veto(io, W.shape[0])
    post, pre, w, shape = _coo(W)
    other = np.flatnonzero(~(core[post] & core[pre]))
    ex = set(zip(post.tolist(), pre.tolist()))
    # block counts are unchanged if the two edges share the group of their targets or of their sources
    same = lambda i, j, k, l: (core[i] == core[k] or core[j] == core[l]) and ok(i, j, k, l)
    done = _swap(post, pre, rng.choice(other, (60 * max(n_swap, 1), 2)), ex, same, max_done=n_swap, once=True)
    if done < n_swap:
        raise RuntimeError(f"sham_rewired made only {done} of {n_swap} swaps")
    return _finish(w, post, pre, shape, done)


def core_kept(W: sp.spmatrix, seed: int = 0, core=None, swaps_per_edge: int = 10) -> sp.csr_matrix:
    """Keep every core->core edge and rewire all others (degree-preserving; no swap may add a core->core edge)."""
    core = leading_core(W) if core is None else core
    rng = np.random.default_rng(seed)
    post, pre, w, shape = _coo(W)
    other = np.flatnonzero(~(core[post] & core[pre]))
    ex = set(zip(post.tolist(), pre.tolist()))
    ok = lambda i, j, k, l: not (core[k] and core[j]) and not (core[i] and core[l])
    done = _swap(post, pre, rng.choice(other, (swaps_per_edge * len(other), 2)), ex, ok)
    return _finish(w, post, pre, shape, done)


def core_removed(W: sp.spmatrix, seed: int = 0, core=None) -> sp.csr_matrix:
    """No rewiring: delete the core->core synapses. (Shrinking them by a factor until the spectral radius matches the
    degree-preserving null is not possible: even at factor 0 the radius stays larger, see core_graph_stats.)"""
    core = leading_core(W) if core is None else core
    post, pre, w, shape = _coo(W)
    keep = ~(core[post] & core[pre])
    return _finish(w[keep], post[keep], pre[keep], shape, 0)


NULLS = {
    "connectome": lambda W, seed=0: sp.csr_matrix(W),
    "degree_preserving": degree_preserving,
    "reciprocity_preserving": reciprocity_preserving,
    "shuffled_weights": shuffle_weights,
    "erdos_renyi": erdos_renyi,
    "no_recurrence": no_recurrence,
    "pn_kc_random": block_rewire,
    "no_apl": remove_group,
    "core_shuffled": core_shuffled,
    "core_dissolved": core_dissolved,
    "core_kept": core_kept,
    "core_removed": core_removed,
    "sham_rewired": sham_rewired,
    "core_dissolved_x5": partial(core_dissolved, rounds=5),
    "sham_rewired_x5": partial(sham_rewired, rounds=5),
}
IO_NULLS = {"core_dissolved", "sham_rewired", "core_dissolved_x5", "sham_rewired_x5"}
GROUP_NULLS = {"pn_kc_random", "no_apl"}


def make_wiring(kind: str, W: sp.spmatrix, seed: int = 0, groups=None, io=None) -> sp.csr_matrix:
    """io = (input_idx, output_idx) is needed only by IO_NULLS. groups (one label per neuron, see connectome.cell_groups) is needed only by the circuit nulls."""
    if kind not in NULLS:
        raise KeyError(f"unknown wiring {kind!r}; choose from {list(NULLS)}")
    if kind in GROUP_NULLS:
        return NULLS[kind](W, seed=seed, groups=groups)
    if kind in IO_NULLS:
        return NULLS[kind](W, seed=seed, io=io)
    return NULLS[kind](W, seed=seed)
