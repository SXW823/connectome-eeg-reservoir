# Experiment 14: main comparisons with CSP refitted inside every tuning fold

Verdict words as in experiments 11 and 12; on BCI IV 2a, where the claims were found, REPLICATED only means that both tests pass.

* **Sensorimotor, path length: KEPT**
* **Central complex, weight placement: KEPT**

## BCI IV 2a (9 subjects)

* Sensorimotor, path length: **REPLICATED** (earlier tuning: REPLICATED)
* Central complex, weight placement: **REPLICATED** (earlier tuning: REPLICATED)
* Share of the gap closed: sensorimotor, shorter paths 74% (66 to 81%); central complex, shuffled weights 60% (46 to 79%)

| test   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:-------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|---------:|
| G_SM   | degree_preserving - connectome | 0.0779 |  0.0579 |  0.1014 |      9 |   9 | 0.0039 | nan      |
| G_CX   | degree_preserving - connectome | 0.0445 |  0.027  |  0.0606 |      8 |   9 | 0.0078 | nan      |
| P1     | hops_short - hops_short_sham   | 0.0624 |  0.0449 |  0.0827 |      9 |   9 | 0.0039 |   0.0156 |
| P2     | shuffled_weights - connectome  | 0.0267 |  0.0156 |  0.0367 |      8 |   9 | 0.0078 |   0.0234 |
| P3     | hops_short - shuffled_weights  | 0.0385 |  0.0183 |  0.0632 |      8 |   9 | 0.0117 |   0.0234 |
| P4     | shuffled_weights - hops_short  | 0.0261 |  0.0145 |  0.0375 |      8 |   9 | 0.0078 |   0.0234 |

Change against the earlier tuning (uncorrected)

| test   |   earlier |   refitted |   change_diff |   change_ci_lo |   change_ci_hi |   change_wins |   change_n |   change_p |
|:-------|----------:|-----------:|--------------:|---------------:|---------------:|--------------:|-----------:|-----------:|
| G_SM   |    0.0858 |     0.0779 |       -0.0079 |        -0.0177 |         0.0021 |             2 |          9 |     0.1641 |
| G_CX   |    0.0499 |     0.0445 |       -0.0054 |        -0.0124 |         0.0029 |             2 |          9 |     0.25   |
| P1     |    0.0645 |     0.0624 |       -0.0021 |        -0.0111 |         0.0065 |             4 |          9 |     0.7344 |
| P2     |    0.0332 |     0.0267 |       -0.0065 |        -0.014  |         0.0005 |             4 |          9 |     0.1641 |
| P3     |    0.0506 |     0.0385 |       -0.0121 |        -0.0181 |        -0.0063 |             1 |          9 |     0.0117 |
| P4     |    0.0243 |     0.0261 |        0.0018 |        -0.0053 |         0.0095 |             4 |          9 |     0.8203 |

Single sizes, refitted (uncorrected)

| subnet               | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |      p |
|:---------------------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|
| sensorimotor_500     | degree_preserving - connectome | 0.1088 |  0.0849 |  0.1425 |      9 |   9 | 0.0039 |
| sensorimotor_1000    | degree_preserving - connectome | 0.047  |  0.0288 |  0.0656 |      9 |   9 | 0.0039 |
| central_complex_500  | degree_preserving - connectome | 0.0358 |  0.0189 |  0.0502 |      8 |   9 | 0.0117 |
| central_complex_1000 | degree_preserving - connectome | 0.0508 |  0.0289 |  0.0718 |      8 |   9 | 0.0078 |
| central_complex_2000 | degree_preserving - connectome | 0.0469 |  0.0315 |  0.0618 |      9 |   9 | 0.0039 |
| sensorimotor_500     | hops_short - hops_short_sham   | 0.0906 |  0.0692 |  0.1136 |      9 |   9 | 0.0039 |
| sensorimotor_1000    | hops_short - hops_short_sham   | 0.0342 |  0.0174 |  0.0532 |      9 |   9 | 0.0039 |
| central_complex_500  | shuffled_weights - connectome  | 0.0084 | -0.007  |  0.0235 |      5 |   9 | 0.4609 |
| central_complex_1000 | shuffled_weights - connectome  | 0.0292 |  0.0144 |  0.043  |      8 |   9 | 0.0078 |
| central_complex_2000 | shuffled_weights - connectome  | 0.0425 |  0.0228 |  0.0633 |      9 |   9 | 0.0039 |
| sensorimotor_500     | hops_short - shuffled_weights  | 0.0598 |  0.0343 |  0.0879 |      9 |   9 | 0.0039 |
| sensorimotor_1000    | hops_short - shuffled_weights  | 0.0173 | -0.0005 |  0.041  |      5 |   9 | 0.1953 |
| central_complex_500  | shuffled_weights - hops_short  | 0.0014 | -0.0089 |  0.0118 |      5 |   9 | 0.7344 |
| central_complex_1000 | shuffled_weights - hops_short  | 0.0312 |  0.0149 |  0.0482 |      8 |   9 | 0.0117 |
| central_complex_2000 | shuffled_weights - hops_short  | 0.0457 |  0.0257 |  0.0659 |      8 |   9 | 0.0078 |

Accuracy, refitted

| subnet               |   connectome |   degree_preserving |   hops_short |   hops_short_sham |   shuffled_weights |
|:---------------------|-------------:|--------------------:|-------------:|------------------:|-------------------:|
| central_complex_1000 |        0.552 |               0.603 |        0.55  |           nan     |              0.581 |
| central_complex_2000 |        0.565 |               0.612 |        0.562 |           nan     |              0.608 |
| central_complex_500  |        0.543 |               0.579 |        0.55  |           nan     |              0.551 |
| sensorimotor_1000    |        0.566 |               0.613 |        0.593 |             0.559 |              0.576 |
| sensorimotor_500     |        0.503 |               0.612 |        0.59  |             0.5   |              0.531 |

## Zhou et al. (20 subjects)

* Sensorimotor, path length: **NOT REPLICATED** (earlier tuning: NOT REPLICATED)
* Central complex, weight placement: **NOT REPLICATED** (earlier tuning: NOT REPLICATED)
* Share of the gap closed: sensorimotor, shorter paths 78% (58 to 92%); central complex, shuffled weights 71% (9 to 111%)

| test   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:-------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|---------:|
| G_SM   | degree_preserving - connectome | 0.0312 |  0.0161 |  0.049  |     19 |  20 | 0.0001 | nan      |
| G_CX   | degree_preserving - connectome | 0.0095 |  0.0028 |  0.0176 |     14 |  20 | 0.0222 | nan      |
| P1     | hops_short - hops_short_sham   | 0.0191 |  0.0054 |  0.0345 |     12 |  20 | 0.04   |   0.1598 |
| P2     | shuffled_weights - connectome  | 0.0068 |  0.0005 |  0.0134 |     13 |  20 | 0.1168 |   0.1748 |
| P3     | hops_short - shuffled_weights  | 0.0111 |  0.0004 |  0.0224 |     14 |  20 | 0.0825 |   0.1748 |
| P4     | shuffled_weights - hops_short  | 0.0079 |  0.0013 |  0.0148 |     13 |  20 | 0.0583 |   0.1748 |

Change against the earlier tuning (uncorrected)

| test   |   earlier |   refitted |   change_diff |   change_ci_lo |   change_ci_hi |   change_wins |   change_n |   change_p |
|:-------|----------:|-----------:|--------------:|---------------:|---------------:|--------------:|-----------:|-----------:|
| G_SM   |    0.0292 |     0.0312 |        0.002  |        -0.0031 |         0.0075 |             9 |         20 |     0.5706 |
| G_CX   |    0.0114 |     0.0095 |       -0.0019 |        -0.0058 |         0.0024 |             9 |         20 |     0.3118 |
| P1     |    0.0172 |     0.0191 |        0.0019 |        -0.0028 |         0.007  |             9 |         20 |     0.6873 |
| P2     |    0.0049 |     0.0068 |        0.0019 |        -0.0025 |         0.0065 |            10 |         20 |     0.5459 |
| P3     |    0.0053 |     0.0111 |        0.0058 |        -0      |         0.0117 |            13 |         20 |     0.0929 |
| P4     |    0.0046 |     0.0079 |        0.0033 |        -0.0016 |         0.0085 |            13 |         20 |     0.173  |

Single sizes, refitted (uncorrected)

| subnet               | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |      p |
|:---------------------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|
| sensorimotor_500     | degree_preserving - connectome | 0.0337 |  0.0153 |  0.055  |     15 |  20 | 0.0038 |
| sensorimotor_1000    | degree_preserving - connectome | 0.0287 |  0.0152 |  0.0441 |     19 |  20 | 0.0002 |
| central_complex_500  | degree_preserving - connectome | 0.001  | -0.0057 |  0.0079 |     11 |  20 | 0.8812 |
| central_complex_1000 | degree_preserving - connectome | 0.0186 |  0.0065 |  0.0332 |     16 |  20 | 0.0035 |
| central_complex_2000 | degree_preserving - connectome | 0.0088 |  0.0023 |  0.0165 |     13 |  20 | 0.0463 |
| sensorimotor_500     | hops_short - hops_short_sham   | 0.0206 |  0.0041 |  0.0383 |     14 |  20 | 0.0478 |
| sensorimotor_1000    | hops_short - hops_short_sham   | 0.0176 |  0.005  |  0.0319 |     14 |  20 | 0.0303 |
| central_complex_500  | shuffled_weights - connectome  | 0.005  | -0.0029 |  0.0126 |     11 |  20 | 0.2856 |
| central_complex_1000 | shuffled_weights - connectome  | 0.0104 |  0.0018 |  0.0195 |     14 |  20 | 0.0439 |
| central_complex_2000 | shuffled_weights - connectome  | 0.005  | -0.0045 |  0.0144 |     10 |  20 | 0.2769 |
| sensorimotor_500     | hops_short - shuffled_weights  | 0.0127 | -0.0023 |  0.0277 |     13 |  20 | 0.0966 |
| sensorimotor_1000    | hops_short - shuffled_weights  | 0.0095 |  0.0003 |  0.0198 |     12 |  20 | 0.1559 |
| central_complex_500  | shuffled_weights - hops_short  | 0.0105 |  0.0039 |  0.0176 |     14 |  20 | 0.016  |
| central_complex_1000 | shuffled_weights - hops_short  | 0.0102 |  0.0027 |  0.0185 |     12 |  20 | 0.0381 |
| central_complex_2000 | shuffled_weights - hops_short  | 0.0029 | -0.0102 |  0.0148 |     11 |  20 | 0.3602 |

Accuracy, refitted

| subnet               |   connectome |   degree_preserving |   hops_short |   hops_short_sham |   shuffled_weights |
|:---------------------|-------------:|--------------------:|-------------:|------------------:|-------------------:|
| central_complex_1000 |        0.316 |               0.335 |        0.317 |           nan     |              0.327 |
| central_complex_2000 |        0.32  |               0.329 |        0.322 |           nan     |              0.325 |
| central_complex_500  |        0.318 |               0.319 |        0.313 |           nan     |              0.323 |
| sensorimotor_1000    |        0.302 |               0.331 |        0.326 |             0.308 |              0.316 |
| sensorimotor_500     |        0.297 |               0.331 |        0.322 |             0.302 |              0.31  |

## High-Gamma (14 subjects)

* Sensorimotor, path length: **REPLICATED** (earlier tuning: REPLICATED)
* Central complex, weight placement: **REPLICATED** (earlier tuning: REPLICATED)
* Share of the gap closed: sensorimotor, shorter paths 85% (74 to 94%); central complex, shuffled weights 59% (50 to 70%)

| test   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:-------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|---------:|
| G_SM   | degree_preserving - connectome | 0.0747 |  0.0552 |  0.0934 |     13 |  14 | 0.0002 | nan      |
| G_CX   | degree_preserving - connectome | 0.0368 |  0.0286 |  0.0457 |     14 |  14 | 0.0001 | nan      |
| P1     | hops_short - hops_short_sham   | 0.0618 |  0.044  |  0.0776 |     13 |  14 | 0.0002 |   0.001  |
| P2     | shuffled_weights - connectome  | 0.0218 |  0.0163 |  0.0274 |     14 |  14 | 0.001  |   0.0029 |
| P3     | hops_short - shuffled_weights  | 0.0419 |  0.0269 |  0.0547 |     12 |  14 | 0.0012 |   0.0029 |
| P4     | shuffled_weights - hops_short  | 0.0172 |  0.0122 |  0.0227 |     14 |  14 | 0.001  |   0.0029 |

Change against the earlier tuning (uncorrected)

| test   |   earlier |   refitted |   change_diff |   change_ci_lo |   change_ci_hi |   change_wins |   change_n |   change_p |
|:-------|----------:|-----------:|--------------:|---------------:|---------------:|--------------:|-----------:|-----------:|
| G_SM   |    0.0763 |     0.0747 |       -0.0015 |        -0.0083 |         0.0042 |             6 |         14 |     0.975  |
| G_CX   |    0.029  |     0.0368 |        0.0078 |         0.0016 |         0.0152 |             9 |         14 |     0.1353 |
| P1     |    0.0622 |     0.0618 |       -0.0004 |        -0.0079 |         0.0069 |             6 |         14 |     0.8077 |
| P2     |    0.0196 |     0.0218 |        0.0022 |        -0.0034 |         0.0089 |             7 |         14 |     0.8017 |
| P3     |    0.04   |     0.0419 |        0.0019 |        -0.0043 |         0.0077 |             8 |         14 |     0.3882 |
| P4     |    0.0165 |     0.0172 |        0.0007 |        -0.004  |         0.0051 |             7 |         14 |     0.5561 |

Single sizes, refitted (uncorrected)

| subnet               | contrast                       |    diff |   ci_lo |   ci_hi |   wins |   n |      p |
|:---------------------|:-------------------------------|--------:|--------:|--------:|-------:|----:|-------:|
| sensorimotor_500     | degree_preserving - connectome |  0.0983 |  0.0735 |  0.1211 |     13 |  14 | 0.0012 |
| sensorimotor_1000    | degree_preserving - connectome |  0.0512 |  0.032  |  0.0694 |     12 |  14 | 0.0023 |
| central_complex_500  | degree_preserving - connectome |  0.0293 |  0.0194 |  0.0398 |     14 |  14 | 0.0001 |
| central_complex_1000 | degree_preserving - connectome |  0.0393 |  0.0272 |  0.0508 |     13 |  14 | 0.0002 |
| central_complex_2000 | degree_preserving - connectome |  0.0418 |  0.0307 |  0.0529 |     14 |  14 | 0.001  |
| sensorimotor_500     | hops_short - hops_short_sham   |  0.0811 |  0.0607 |  0.1    |     13 |  14 | 0.0012 |
| sensorimotor_1000    | hops_short - hops_short_sham   |  0.0425 |  0.0252 |  0.0584 |     13 |  14 | 0.0052 |
| central_complex_500  | shuffled_weights - connectome  |  0.009  | -0.0007 |  0.0181 |     11 |  14 | 0.0686 |
| central_complex_1000 | shuffled_weights - connectome  |  0.023  |  0.0133 |  0.0327 |     12 |  14 | 0.0012 |
| central_complex_2000 | shuffled_weights - connectome  |  0.0334 |  0.0268 |  0.0401 |     14 |  14 | 0.001  |
| sensorimotor_500     | hops_short - shuffled_weights  |  0.0534 |  0.0342 |  0.0699 |     12 |  14 | 0.0019 |
| sensorimotor_1000    | hops_short - shuffled_weights  |  0.0304 |  0.014  |  0.0445 |     13 |  14 | 0.0091 |
| central_complex_500  | shuffled_weights - hops_short  | -0.0007 | -0.0104 |  0.0072 |      8 |  14 | 0.8077 |
| central_complex_1000 | shuffled_weights - hops_short  |  0.0202 |  0.0102 |  0.0301 |     12 |  14 | 0.0023 |
| central_complex_2000 | shuffled_weights - hops_short  |  0.0322 |  0.0249 |  0.0407 |     14 |  14 | 0.001  |

Accuracy, refitted

| subnet               |   connectome |   degree_preserving |   hops_short |   hops_short_sham |   shuffled_weights |
|:---------------------|-------------:|--------------------:|-------------:|------------------:|-------------------:|
| central_complex_1000 |        0.634 |               0.674 |        0.637 |           nan     |              0.657 |
| central_complex_2000 |        0.639 |               0.68  |        0.64  |           nan     |              0.672 |
| central_complex_500  |        0.625 |               0.654 |        0.635 |           nan     |              0.634 |
| sensorimotor_1000    |        0.629 |               0.681 |        0.673 |             0.631 |              0.643 |
| sensorimotor_500     |        0.577 |               0.676 |        0.66  |             0.579 |              0.607 |
