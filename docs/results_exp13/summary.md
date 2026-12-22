# Experiment 13: disjoint input and readout, and the sign of glutamate

* **Weight placement on the central complex without input/readout overlap: UNCLEAR (one data set only)**

## Primary: shuffled weights - connectome, disjoint input/readout (two-sided Wilcoxon, Holm over two)

| test   | data       | contrast                      |   diff |   ci_lo |   ci_hi |   wins |   n |     p |   p_holm |
|:-------|:-----------|:------------------------------|-------:|--------:|--------:|-------:|----:|------:|---------:|
| O1     | BCI IV 2a  | shuffled_weights - connectome | 0.0099 |  0.0015 |  0.018  |      6 |   9 | 0.082 |   0.082  |
| O2     | High-Gamma | shuffled_weights - connectome | 0.0101 |  0.0051 |  0.0149 |     11 |  14 | 0.004 |   0.0081 |

## Secondary, disjoint input/readout (uncorrected)

| data       | units                    | contrast                       |    diff |   ci_lo |   ci_hi |   wins |   n |      p |
|:-----------|:-------------------------|:-------------------------------|--------:|--------:|--------:|-------:|----:|-------:|
| BCI IV 2a  | all sizes                | degree_preserving - connectome |  0.0236 |  0.0149 |  0.032  |      9 |   9 | 0.0039 |
| BCI IV 2a  | central_complex_dio_500  | degree_preserving - connectome |  0.0189 |  0.0026 |  0.0365 |      6 |   9 | 0.0742 |
| BCI IV 2a  | central_complex_dio_1000 | degree_preserving - connectome |  0.028  |  0.0187 |  0.037  |      9 |   9 | 0.0039 |
| BCI IV 2a  | central_complex_dio_2000 | degree_preserving - connectome |  0.0238 |  0.017  |  0.0328 |      9 |   9 | 0.0039 |
| BCI IV 2a  | all sizes                | shuffled_weights - connectome  |  0.0099 |  0.0013 |  0.0182 |      6 |   9 | 0.082  |
| BCI IV 2a  | central_complex_dio_500  | shuffled_weights - connectome  |  0.0048 | -0.0104 |  0.0211 |      5 |   9 | 0.5703 |
| BCI IV 2a  | central_complex_dio_1000 | shuffled_weights - connectome  |  0.0129 |  0.0058 |  0.0202 |      8 |   9 | 0.0195 |
| BCI IV 2a  | central_complex_dio_2000 | shuffled_weights - connectome  |  0.012  |  0.0015 |  0.0238 |      7 |   9 | 0.0742 |
| BCI IV 2a  | all sizes                | shuffled_weights - hops_short  |  0.0101 |  0.0031 |  0.0163 |      7 |   9 | 0.0391 |
| BCI IV 2a  | central_complex_dio_500  | shuffled_weights - hops_short  |  0.0039 | -0.0083 |  0.0157 |      6 |   9 | 0.4258 |
| BCI IV 2a  | central_complex_dio_1000 | shuffled_weights - hops_short  |  0.015  |  0.0073 |  0.0228 |      7 |   9 | 0.0195 |
| BCI IV 2a  | central_complex_dio_2000 | shuffled_weights - hops_short  |  0.0113 |  0.0013 |  0.0218 |      6 |   9 | 0.0977 |
| BCI IV 2a  | all sizes                | hops_short - connectome        | -0.0002 | -0.004  |  0.0034 |      4 |   9 | 0.9688 |
| BCI IV 2a  | central_complex_dio_500  | hops_short - connectome        |  0.0009 | -0.0095 |  0.0108 |      4 |   9 | 0.7344 |
| BCI IV 2a  | central_complex_dio_1000 | hops_short - connectome        | -0.0022 | -0.0054 |  0.0022 |      1 |   9 | 0.1133 |
| BCI IV 2a  | central_complex_dio_2000 | hops_short - connectome        |  0.0006 | -0.005  |  0.0059 |      6 |   9 | 0.8008 |
| High-Gamma | all sizes                | degree_preserving - connectome |  0.0211 |  0.0157 |  0.0268 |     14 |  14 | 0.0001 |
| High-Gamma | central_complex_dio_500  | degree_preserving - connectome |  0.0127 |  0.004  |  0.0215 |     10 |  14 | 0.0237 |
| High-Gamma | central_complex_dio_1000 | degree_preserving - connectome |  0.0239 |  0.0163 |  0.0312 |     13 |  14 | 0.0012 |
| High-Gamma | central_complex_dio_2000 | degree_preserving - connectome |  0.0268 |  0.0163 |  0.0395 |     13 |  14 | 0.0012 |
| High-Gamma | all sizes                | shuffled_weights - connectome  |  0.0101 |  0.0052 |  0.0148 |     11 |  14 | 0.004  |
| High-Gamma | central_complex_dio_500  | shuffled_weights - connectome  |  0.0007 | -0.0061 |  0.0075 |      6 |  14 | 0.8887 |
| High-Gamma | central_complex_dio_1000 | shuffled_weights - connectome  |  0.0126 |  0.0049 |  0.02   |     10 |  14 | 0.0185 |
| High-Gamma | central_complex_dio_2000 | shuffled_weights - connectome  |  0.0169 |  0.0096 |  0.0249 |     12 |  14 | 0.0017 |
| High-Gamma | all sizes                | shuffled_weights - hops_short  |  0.0092 |  0.0052 |  0.013  |     11 |  14 | 0.0017 |
| High-Gamma | central_complex_dio_500  | shuffled_weights - hops_short  |  0.0016 | -0.0063 |  0.0092 |      9 |  14 | 0.6602 |
| High-Gamma | central_complex_dio_1000 | shuffled_weights - hops_short  |  0.0137 |  0.0085 |  0.0188 |     12 |  14 | 0.0021 |
| High-Gamma | central_complex_dio_2000 | shuffled_weights - hops_short  |  0.0122 |  0.0043 |  0.0194 |     10 |  14 | 0.0156 |
| High-Gamma | all sizes                | hops_short - connectome        |  0.0009 | -0.0026 |  0.0048 |      7 |  14 | 0.9165 |
| High-Gamma | central_complex_dio_500  | hops_short - connectome        | -0.0009 | -0.0072 |  0.0055 |      7 |  14 | 0.753  |
| High-Gamma | central_complex_dio_1000 | hops_short - connectome        | -0.0011 | -0.0068 |  0.0042 |      7 |  14 | 0.9442 |
| High-Gamma | central_complex_dio_2000 | hops_short - connectome        |  0.0047 | -0.0015 |  0.0116 |      9 |  14 | 0.1727 |

## Glutamate excitatory, BCI IV 2a (uncorrected)

| region   | contrast                       |   diff |   ci_lo |   ci_hi |   wins |   n |      p |
|:---------|:-------------------------------|-------:|--------:|--------:|-------:|----:|-------:|
| SM       | degree_preserving - connectome | 0.0815 |  0.058  |  0.1096 |      9 |   9 | 0.0039 |
| SM       | hops_short - hops_short_sham   | 0.0641 |  0.0432 |  0.0876 |      9 |   9 | 0.0039 |
| SM       | hops_short - connectome        | 0.065  |  0.0449 |  0.0893 |      9 |   9 | 0.0039 |
| CX       | degree_preserving - connectome | 0.0035 | -0.0073 |  0.0141 |      5 |   9 | 0.5703 |
| CX       | shuffled_weights - connectome  | 0.0113 |  0.0056 |  0.0183 |      8 |   9 | 0.0078 |

## Share of the gap closed (ratio of means, 95% bootstrap CI)

* BCI IV 2a, no overlap: 42% (8 to 63%)
* High-Gamma, no overlap: 48% (28 to 67%)
* glutamate excitatory, SM shorter paths: 80% (72 to 87%)
* glutamate excitatory, CX weights shuffled: 324% (-2096 to 2807%)

## Accuracy

|                                                                    |   connectome |   degree_preserving |   erdos_renyi |   hops_short |   no_recurrence |   reciprocity_preserving |   shuffled_weights |   hops_short_sham |
|:-------------------------------------------------------------------|-------------:|--------------------:|--------------:|-------------:|----------------:|-------------------------:|-------------------:|------------------:|
| ('BCI IV 2a', 'central_complex_dio_1000')                          |        0.581 |               0.609 |         0.618 |        0.579 |            0.25 |                    0.607 |              0.594 |           nan     |
| ('BCI IV 2a', 'central_complex_dio_2000')                          |        0.588 |               0.612 |         0.626 |        0.589 |            0.25 |                    0.612 |              0.6   |           nan     |
| ('BCI IV 2a', 'central_complex_dio_500')                           |        0.577 |               0.596 |         0.601 |        0.578 |            0.25 |                    0.592 |              0.582 |           nan     |
| ('BCI IV 2a, glutamate excitatory', 'central_complex_gluexc_1000') |        0.543 |               0.549 |       nan     |      nan     |          nan    |                  nan     |              0.552 |           nan     |
| ('BCI IV 2a, glutamate excitatory', 'central_complex_gluexc_2000') |        0.56  |               0.559 |       nan     |      nan     |          nan    |                  nan     |              0.581 |           nan     |
| ('BCI IV 2a, glutamate excitatory', 'central_complex_gluexc_500')  |        0.546 |               0.551 |       nan     |      nan     |          nan    |                  nan     |              0.55  |           nan     |
| ('BCI IV 2a, glutamate excitatory', 'sensorimotor_gluexc_1000')    |        0.557 |               0.616 |       nan     |        0.593 |          nan    |                  nan     |            nan     |             0.561 |
| ('BCI IV 2a, glutamate excitatory', 'sensorimotor_gluexc_500')     |        0.508 |               0.613 |       nan     |        0.603 |          nan    |                  nan     |            nan     |             0.506 |
| ('High-Gamma', 'central_complex_dio_1000')                         |        0.648 |               0.672 |       nan     |        0.647 |          nan    |                  nan     |              0.661 |           nan     |
| ('High-Gamma', 'central_complex_dio_2000')                         |        0.655 |               0.682 |       nan     |        0.659 |          nan    |                  nan     |              0.672 |           nan     |
| ('High-Gamma', 'central_complex_dio_500')                          |        0.65  |               0.662 |       nan     |        0.649 |          nan    |                  nan     |              0.65  |           nan     |
