"""Leaky echo state network with a fixed sparse recurrent matrix and a trained linear readout."""
from __future__ import annotations

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def spectral_radius(W: sp.spmatrix) -> float:
    if W.nnz == 0:
        return 0.0
    n = W.shape[0]
    if n <= 600:
        return float(np.max(np.abs(np.linalg.eigvals(W.toarray()))))
    try:
        v = spla.eigs(W.astype(np.float64), k=1, which="LM", return_eigenvectors=False, maxiter=5000, tol=1e-6)
        return float(np.abs(v[0]))
    except spla.ArpackNoConvergence as e:  # fall back to the best estimate
        return float(np.max(np.abs(e.eigenvalues))) if len(e.eigenvalues) else float(np.max(np.abs(np.linalg.eigvals(W.toarray()))))


class Reservoir:
    """x[t+1] = (1 - a) x[t] + a * tanh(rho * W_hat x[t] + s_in * W_in u[t] + b)

    norm="radius": W_hat is W scaled to unit spectral radius, so rho is the effective spectral radius for every
    wiring. norm="fro": W_hat = W / (||W||_F / sqrt(n)), the radius a random matrix with the same entry variance
    would have (circular law). Wirings with the same weight multiset (connectome, degree-preserving, shuffled)
    then get identical synaptic gain, and only the arrangement of the weights differs.
    Input goes only to `input_idx` neurons, through a random dense mask.
    """

    def __init__(self, W: sp.spmatrix, input_idx: np.ndarray, n_inputs: int, rho: float = 0.9, leak: float = 0.3,
                 input_scale: float = 1.0, bias: float = 0.0, seed: int = 0, input_density: float = 1.0,
                 norm: str = "radius", kwta_idx: np.ndarray | None = None, kwta_frac: float = 0.0):
        rng = np.random.default_rng(seed)
        self.n = W.shape[0]
        r = spectral_radius(W)
        self.raw_radius = r
        if norm == "radius":
            scale = r
        elif norm == "fro":
            scale = float(np.sqrt((sp.csr_matrix(W).data ** 2).sum() / self.n))
        else:
            raise ValueError(f"unknown norm {norm!r}")
        self.norm = norm
        self.W = (sp.csr_matrix(W) / scale) if scale > 0 else sp.csr_matrix(W.shape)
        self.unit_radius = r / scale if scale > 0 else 0.0  # true spectral radius of W_hat (1 for norm="radius")
        self.rho, self.leak, self.input_scale, self.bias = rho, leak, input_scale, bias
        Win = np.zeros((self.n, n_inputs))
        block = rng.uniform(-1, 1, (len(input_idx), n_inputs))
        if input_density < 1.0:
            block *= rng.random(block.shape) < input_density
        Win[input_idx] = block
        self.Win = Win
        self.alive = np.ones(self.n, bool)
        # k-winners-take-all on a group (e.g. Kenyon cells): after each step only the kwta_frac most active
        # neurons of the group keep their state, the rest are set to 0 (an idealised APL feedback inhibition).
        self.kwta_idx = None if kwta_idx is None or kwta_frac <= 0 else np.asarray(kwta_idx, int)
        self.kwta_k = 0 if self.kwta_idx is None else max(1, int(round(kwta_frac * len(self.kwta_idx))))

    def prune(self, idx: np.ndarray) -> None:
        """Silence neurons (lesion): they no longer receive, send or report activity. Not re-normalised."""
        self.alive[np.asarray(idx, int)] = False

    def run(self, U: np.ndarray) -> np.ndarray:
        """U: (batch, T, n_inputs) -> states (batch, T, n)."""
        B, T, _ = U.shape
        x = np.zeros((B, self.n))
        out = np.empty((B, T, self.n), dtype=np.float32)
        Wt = (self.rho * self.W).T.tocsr()  # x @ W^T
        mask = self.alive.astype(np.float64)
        drive = self.input_scale * (U @ self.Win.T) + self.bias
        for t in range(T):
            pre = (x @ Wt) if self.W.nnz else 0.0
            x = (1 - self.leak) * x + self.leak * np.tanh(pre + drive[:, t])
            if self.kwta_idx is not None:
                g = x[:, self.kwta_idx]
                thr = np.partition(g, -self.kwta_k, axis=1)[:, -self.kwta_k][:, None]
                x[:, self.kwta_idx] = np.where(g >= thr, g, 0.0)
            x *= mask
            out[:, t] = x
        return out


def state_features(states: np.ndarray, readout_idx: np.ndarray | None = None, n_windows: int = 4,
                   mode: str = "windows", tail: float = 0.15) -> np.ndarray:
    """mode="windows": average states in n_windows equal time windows plus mean squared activity.
    mode="final": average over only the last `tail` fraction of the trial, so the readout sees the trial history
    only through what the reservoir remembers (this is the setting in which recurrence must matter)."""
    S = states if readout_idx is None else states[:, :, readout_idx]
    B, T, N = S.shape
    if mode == "final":
        k = max(1, int(round(tail * T)))
        return S[:, -k:].mean(1)
    edges = np.linspace(0, T, n_windows + 1).astype(int)
    parts = [S[:, a:b].mean(1) for a, b in zip(edges[:-1], edges[1:])]
    parts.append((S ** 2).mean(1))
    return np.concatenate(parts, axis=1)
