"""Standard BCI baselines: CSP+LDA (filter-bank-free) and EEGNet-8,2 (Lawhern et al. 2018)."""
from __future__ import annotations

import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline


def csp_lda(n_components: int = 8):
    from mne.decoding import CSP

    return make_pipeline(CSP(n_components=n_components, reg="ledoit_wolf", log=True), LinearDiscriminantAnalysis())


class EEGNetClassifier:
    """Minimal sklearn-style wrapper around EEGNet-8,2. Input X: (trials, ch, samples) at 128-250 Hz."""

    def __init__(self, n_classes: int = 4, epochs: int = 300, lr: float = 1e-3, batch_size: int = 32, seed: int = 0,
                 device: str | None = None, F1: int = 8, D: int = 2, dropout: float = 0.5):
        self.n_classes, self.epochs, self.lr, self.bs, self.seed = n_classes, epochs, lr, batch_size, seed
        self.F1, self.D, self.dropout = F1, D, dropout
        self.device = device

    def _net(self, n_ch: int, n_t: int):
        import torch.nn as nn

        F1, D, F2 = self.F1, self.D, self.F1 * self.D
        return nn.Sequential(
            nn.Conv2d(1, F1, (1, 64), padding=(0, 32), bias=False), nn.BatchNorm2d(F1),
            nn.Conv2d(F1, F1 * D, (n_ch, 1), groups=F1, bias=False), nn.BatchNorm2d(F1 * D), nn.ELU(),
            nn.AvgPool2d((1, 4)), nn.Dropout(self.dropout),
            nn.Conv2d(F1 * D, F1 * D, (1, 16), padding=(0, 8), groups=F1 * D, bias=False),
            nn.Conv2d(F1 * D, F2, 1, bias=False), nn.BatchNorm2d(F2), nn.ELU(),
            nn.AvgPool2d((1, 8)), nn.Dropout(self.dropout), nn.Flatten(),
            nn.LazyLinear(self.n_classes),
        )

    def fit(self, X, y):
        import torch

        torch.manual_seed(self.seed)
        dev = self.device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.dev = dev
        self.scale = np.std(X) + 1e-12
        Xt = torch.tensor(X / self.scale, dtype=torch.float32).unsqueeze(1)
        yt = torch.tensor(y, dtype=torch.long)
        self.model = self._net(X.shape[1], X.shape[2]).to(dev)
        self.model(Xt[:2].to(dev))  # initialise lazy layer
        opt = torch.optim.Adam(self.model.parameters(), lr=self.lr)
        lossf = torch.nn.CrossEntropyLoss()
        g = torch.Generator().manual_seed(self.seed)
        self.model.train()
        for _ in range(self.epochs):
            perm = torch.randperm(len(yt), generator=g)
            for i in range(0, len(yt), self.bs):
                idx = perm[i:i + self.bs]
                opt.zero_grad()
                loss = lossf(self.model(Xt[idx].to(dev)), yt[idx].to(dev))
                loss.backward()
                opt.step()
        return self

    def predict_proba(self, X):
        import torch

        self.model.eval()
        with torch.no_grad():
            Xt = torch.tensor(X / self.scale, dtype=torch.float32).unsqueeze(1).to(self.dev)
            return torch.softmax(self.model(Xt), -1).cpu().numpy()

    def predict(self, X):
        return self.predict_proba(X).argmax(1)

    def score(self, X, y):
        return float((self.predict(X) == y).mean())
