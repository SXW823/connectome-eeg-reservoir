# Experiment 12: second frozen replication (High-Gamma Dataset, 14 of 14 subjects pass the gate)

* **Sensorimotor, path length: REPLICATED**
* **Central complex, weight placement: REPLICATED**

## Precondition

| test   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |     dz |      p |
|:-------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|-------:|
| G_SM   | degree_preserving - connectome | 0.0763 |  0.0559 |  0.0946 |     14 |  14 | 2.0344 | 0.0001 |
| G_CX   | degree_preserving - connectome | 0.029  |  0.0198 |  0.0374 |     12 |  14 | 1.6588 | 0.0006 |

## Primary tests (two-sided Wilcoxon, Holm over four)

| test   | prediction                                            |   diff |   ci_lo |   ci_hi |   wins |   n |     dz |      p |   p_holm |
|:-------|:------------------------------------------------------|-------:|--------:|--------:|-------:|----:|-------:|-------:|---------:|
| P1     | sensorimotor: shorter paths beat the 4% control       | 0.0622 |  0.0445 |  0.0788 |     13 |  14 | 1.8058 | 0.0002 |   0.0007 |
| P2     | central complex: shuffled weights beat the connectome | 0.0196 |  0.0144 |  0.025  |     14 |  14 | 1.8436 | 0.0001 |   0.0005 |
| P3     | sensorimotor: shorter paths beat shuffled weights     | 0.04   |  0.0266 |  0.0521 |     13 |  14 | 1.5729 | 0.0023 |   0.0023 |
| P4     | central complex: shuffled weights beat shorter paths  | 0.0165 |  0.0119 |  0.0213 |     13 |  14 | 1.7716 | 0.0002 |   0.0007 |

## Share of the gap closed (ratio of means, 95% bootstrap CI)

* SM, shorter paths: 78% (67 to 88%)
* CX, weights shuffled: 67% (54 to 84%)

## Pooled over both replications (Stouffer, weights sqrt(n), uncorrected, not part of the verdict)

| test   |   exp11 |   exp12 |      p |
|:-------|--------:|--------:|-------:|
| G_SM   |  0.0292 |  0.0763 | 0      |
| G_CX   |  0.0114 |  0.029  | 0      |
| P1     |  0.0172 |  0.0622 | 0.0003 |
| P2     |  0.0049 |  0.0196 | 0.0024 |
| P3     |  0.0053 |  0.04   | 0.0015 |
| P4     |  0.0046 |  0.0165 | 0.0031 |

## Secondary (not part of the verdict, uncorrected)

| contrast                                     |    diff |   ci_lo |   ci_hi |   wins |   n |      dz |      p |
|:---------------------------------------------|--------:|--------:|--------:|-------:|----:|--------:|-------:|
| SM: many moved, same length - length free    | -0.065  | -0.0782 | -0.0504 |      0 |  14 | -2.3322 | 0.0001 |
| SM: many moved, same length - connectome     |  0.0038 | -0.0072 |  0.0133 |      8 |  14 |  0.1835 | 0.2676 |
| CX: weights shuffled per source - connectome |  0.0086 |  0.0003 |  0.0169 |      9 |  14 |  0.5204 | 0.0934 |
| SM 2000: shorter paths - 4% control          |  0.0109 |  0.0021 |  0.0194 |     11 |  14 |  0.6292 | 0.0494 |
| SM 2000: gap                                 |  0.0267 |  0.0183 |  0.0344 |     13 |  14 |  1.6472 | 0.0002 |

## All 14 subjects, without the gate (sensorimotor: REPLICATED; central complex: REPLICATED)

| test   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |     dz |      p |
|:-------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|-------:|
| G_SM   | degree_preserving - connectome | 0.0763 |  0.0567 |  0.0942 |     14 |  14 | 2.0344 | 0.0001 |
| G_CX   | degree_preserving - connectome | 0.029  |  0.0199 |  0.0377 |     12 |  14 | 1.6588 | 0.0006 |

| test   | prediction                                            |   diff |   ci_lo |   ci_hi |   wins |   n |     dz |      p |   p_holm |
|:-------|:------------------------------------------------------|-------:|--------:|--------:|-------:|----:|-------:|-------:|---------:|
| P1     | sensorimotor: shorter paths beat the 4% control       | 0.0622 |  0.0439 |  0.0782 |     13 |  14 | 1.8058 | 0.0002 |   0.0007 |
| P2     | central complex: shuffled weights beat the connectome | 0.0196 |  0.0143 |  0.0251 |     14 |  14 | 1.8436 | 0.0001 |   0.0005 |
| P3     | sensorimotor: shorter paths beat shuffled weights     | 0.04   |  0.026  |  0.0523 |     13 |  14 | 1.5729 | 0.0023 |   0.0023 |
| P4     | central complex: shuffled weights beat shorter paths  | 0.0165 |  0.012  |  0.0214 |     13 |  14 | 1.7716 | 0.0002 |   0.0007 |

## Accuracy, subjects that pass the gate

| subnet               |   connectome |   degree_preserving |   hops_fixed |   hops_free |   hops_short |   hops_short_sham |   shuffled_weights |   weights_pre |
|:---------------------|-------------:|--------------------:|-------------:|------------:|-------------:|------------------:|-------------------:|--------------:|
| central_complex_1000 |        0.636 |               0.671 |        0.646 |       0.648 |        0.641 |             0.637 |              0.66  |         0.646 |
| central_complex_2000 |        0.64  |               0.675 |        0.65  |       0.66  |        0.643 |             0.642 |              0.666 |         0.656 |
| central_complex_500  |        0.631 |               0.649 |        0.633 |       0.638 |        0.632 |             0.633 |              0.64  |         0.631 |
| sensorimotor_1000    |        0.63  |               0.683 |        0.638 |       0.677 |        0.67  |             0.625 |              0.645 |         0.647 |
| sensorimotor_2000    |        0.659 |               0.686 |        0.667 |       0.673 |        0.668 |             0.657 |              0.67  |         0.672 |
| sensorimotor_500     |        0.577 |               0.677 |        0.577 |       0.669 |        0.657 |             0.577 |              0.602 |         0.607 |

## Gate

|   subject |   n_train |   csp_lda_train_cv | included   |   csp_lda_test |
|----------:|----------:|-------------------:|:-----------|---------------:|
|         1 |       160 |              0.65  | True       |          0.662 |
|         2 |       288 |              0.659 | True       |          0.66  |
|         3 |       288 |              0.865 | True       |          0.826 |
|         4 |       288 |              0.882 | True       |          0.889 |
|         5 |       288 |              0.774 | True       |          0.729 |
|         6 |       288 |              0.711 | True       |          0.674 |
|         7 |       288 |              0.632 | True       |          0.562 |
|         8 |       288 |              0.847 | True       |          0.889 |
|         9 |       288 |              0.598 | True       |          0.385 |
|        10 |       288 |              0.743 | True       |          0.698 |
|        11 |       288 |              0.615 | True       |          0.559 |
|        12 |       288 |              0.9   | True       |          0.601 |
|        13 |       288 |              0.704 | True       |          0.608 |
|        14 |       288 |              0.833 | True       |          0.799 |

