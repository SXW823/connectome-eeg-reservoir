# Experiment 11: frozen replication (Zhou et al. 2021, 20 subjects)

* **Sensorimotor, path length: NOT REPLICATED**
* **Central complex, weight placement: NOT REPLICATED**

## Precondition: the connectome loses to the random graph

| test   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |     dz |      p |
|:-------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|-------:|
| G_SM   | degree_preserving - connectome | 0.0292 |  0.0133 |  0.0482 |     15 |  20 | 0.7139 | 0.0013 |
| G_CX   | degree_preserving - connectome | 0.0114 |  0.0044 |  0.0196 |     14 |  20 | 0.6368 | 0.0061 |

## Primary tests (two-sided Wilcoxon, Holm over four)

| test   | prediction                                            |   diff |   ci_lo |   ci_hi |   wins |   n |     dz |      p |   p_holm |
|:-------|:------------------------------------------------------|-------:|--------:|--------:|-------:|----:|-------:|-------:|---------:|
| P1     | sensorimotor: shorter paths beat the 4% control       | 0.0172 |  0.0038 |  0.0324 |     10 |  20 | 0.5018 | 0.1054 |   0.4216 |
| P2     | central complex: shuffled weights beat the connectome | 0.0049 | -0.0007 |  0.0112 |     11 |  20 | 0.3483 | 0.4524 |   0.865  |
| P3     | sensorimotor: shorter paths beat shuffled weights     | 0.0053 | -0.0058 |  0.0147 |     12 |  20 | 0.2253 | 0.1119 |   0.4216 |
| P4     | central complex: shuffled weights beat shorter paths  | 0.0046 | -0.001  |  0.011  |      9 |  20 | 0.3192 | 0.4325 |   0.865  |

## Share of the gap closed (ratio of means, 95% bootstrap CI)

* SM, shorter paths: 72% (43 to 96%)
* CX, weights shuffled: 43% (-11 to 65%)

## Secondary (not part of the verdict, uncorrected)

| contrast                                     |    diff |   ci_lo |   ci_hi |   wins |   n |      dz |      p |
|:---------------------------------------------|--------:|--------:|--------:|-------:|----:|--------:|-------:|
| SM: many moved, same length - length free    | -0.0172 | -0.0339 | -0.001  |      7 |  20 | -0.4497 | 0.0637 |
| SM: many moved, same length - connectome     |  0.0069 | -0.0004 |  0.0152 |     12 |  20 |  0.3805 | 0.2179 |
| CX: weights shuffled per source - connectome |  0.0025 | -0.003  |  0.0078 |     13 |  20 |  0.1962 | 0.2179 |
| SM 2000: shorter paths - 4% control          |  0.0039 | -0.0062 |  0.0171 |     10 |  20 |  0.1389 | 0.9839 |
| SM 2000: gap                                 |  0.012  | -0.0031 |  0.0279 |     13 |  20 |  0.337  | 0.2305 |

## Accuracy

| subnet               |   connectome |   degree_preserving |   hops_fixed |   hops_free |   hops_short |   hops_short_sham |   shuffled_weights |   weights_pre |
|:---------------------|-------------:|--------------------:|-------------:|------------:|-------------:|------------------:|-------------------:|--------------:|
| sensorimotor_500     |        0.296 |               0.329 |        0.303 |       0.322 |        0.319 |             0.298 |              0.315 |         0.308 |
| sensorimotor_1000    |        0.304 |               0.329 |        0.311 |       0.326 |        0.323 |             0.31  |              0.317 |         0.316 |
| sensorimotor_2000    |        0.316 |               0.328 |        0.321 |       0.332 |        0.321 |             0.317 |              0.323 |         0.323 |
| central_complex_500  |        0.317 |               0.318 |        0.315 |       0.314 |        0.318 |             0.312 |              0.319 |         0.313 |
| central_complex_1000 |        0.319 |               0.333 |        0.319 |       0.327 |        0.315 |             0.317 |              0.325 |         0.322 |
| central_complex_2000 |        0.316 |               0.334 |        0.325 |       0.329 |        0.319 |             0.321 |              0.322 |         0.323 |

CSP+LDA: mean 0.307, range 0.242-0.492 (chance 0.25)

