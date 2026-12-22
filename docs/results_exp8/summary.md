# Experiment 8: is the dense core the cause of the connectome's deficit?

Reproducibility: 540 connectome runs repeated from exp4/exp7, mean |accuracy change| 0.0000, max 0.0000, identical 100%.

## Clean accuracy (mean over subjects x seeds)

| subnet                   |   connectome |   sham_rewired |   sham_rewired_x5 |   core_shuffled |   core_removed |   core_dissolved |   core_dissolved_x5 |   core_kept |   degree_preserving |
|:-------------------------|-------------:|---------------:|------------------:|----------------:|---------------:|-----------------:|--------------------:|------------:|--------------------:|
| central_complex_1000     |        0.547 |          0.556 |             0.568 |           0.549 |          0.545 |            0.558 |               0.574 |       0.606 |               0.608 |
| central_complex_2000     |        0.563 |          0.569 |             0.569 |           0.569 |          0.564 |            0.572 |               0.593 |       0.598 |               0.606 |
| central_complex_500      |        0.536 |          0.541 |             0.553 |           0.544 |          0.543 |            0.548 |               0.554 |       0.581 |               0.581 |
| central_complex_dio_1000 |        0.581 |          0.587 |             0.58  |           0.585 |          0.583 |            0.59  |               0.591 |       0.609 |               0.609 |
| central_complex_dio_2000 |        0.588 |          0.587 |             0.583 |           0.586 |          0.59  |            0.591 |               0.596 |       0.605 |               0.612 |
| central_complex_dio_500  |        0.577 |          0.58  |             0.582 |           0.573 |          0.571 |            0.581 |               0.579 |       0.589 |               0.596 |
| mushroom_body_1000       |        0.545 |        nan     |           nan     |           0.56  |          0.547 |          nan     |             nan     |       0.558 |               0.555 |
| mushroom_body_2000       |        0.549 |        nan     |           nan     |           0.56  |          0.537 |          nan     |             nan     |       0.568 |               0.561 |
| mushroom_body_500        |        0.534 |        nan     |           nan     |           0.543 |          0.532 |          nan     |             nan     |       0.543 |               0.544 |
| sensorimotor_1000        |        0.552 |          0.595 |             0.593 |           0.579 |          0.562 |            0.605 |               0.605 |       0.608 |               0.615 |
| sensorimotor_2000        |        0.598 |          0.608 |             0.597 |           0.597 |          0.6   |            0.609 |               0.613 |       0.621 |               0.627 |
| sensorimotor_500         |        0.504 |          0.596 |             0.592 |           0.536 |          0.497 |            0.599 |               0.599 |       0.607 |               0.613 |

## Paired contrasts, region mean (accuracy difference; gap_closed = share of the all-rewired minus connectome gap)

| unit                | contrast     | wiring            | reference         |    diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |   gap_closed |
|:--------------------|:-------------|:------------------|:------------------|--------:|--------:|--------:|-------:|----:|-------:|---------:|-------------:|
| central_complex     | arrangement  | core_shuffled     | connectome        |  0.0055 |  0.002  |  0.0088 |      8 |   9 | 0.0195 |   0.0391 |       0.1092 |
| central_complex_dio | arrangement  | core_shuffled     | connectome        | -0.0006 | -0.0033 |  0.0025 |      4 |   9 | 0.6523 |   0.6523 |      -0.0262 |
| mushroom_body       | arrangement  | core_shuffled     | connectome        |  0.0113 |  0.0051 |  0.017  |      7 |   9 | 0.0195 | nan      |       1.0655 |
| sensorimotor        | arrangement  | core_shuffled     | connectome        |  0.0194 |  0.0108 |  0.0279 |      9 |   9 | 0.0039 |   0.0117 |       0.2906 |
| central_complex     | dissolved    | core_dissolved    | connectome        |  0.0106 |  0.0071 |  0.0137 |      9 |   9 | 0.0039 |   0.0117 |       0.2117 |
| central_complex_dio | dissolved    | core_dissolved    | connectome        |  0.0053 |  0.0011 |  0.0097 |      7 |   9 | 0.0742 |   0.0742 |       0.2249 |
| sensorimotor        | dissolved    | core_dissolved    | connectome        |  0.0528 |  0.0369 |  0.0702 |      9 |   9 | 0.0039 |   0.0117 |       0.7915 |
| central_complex     | dissolved_x5 | core_dissolved_x5 | connectome        |  0.025  |  0.0187 |  0.0316 |      9 |   9 | 0.0039 |   0.0117 |       0.5013 |
| central_complex_dio | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0065 |  0.0002 |  0.0131 |      6 |   9 | 0.1289 |   0.1289 |       0.2773 |
| sensorimotor        | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0541 |  0.0395 |  0.068  |      9 |   9 | 0.0039 |   0.0117 |       0.8108 |
| central_complex     | gap          | degree_preserving | connectome        |  0.0499 |  0.0356 |  0.0648 |      9 |   9 | 0.0039 |   0.0117 |       1      |
| central_complex_dio | gap          | degree_preserving | connectome        |  0.0236 |  0.0151 |  0.0323 |      9 |   9 | 0.0039 |   0.0117 |       1      |
| mushroom_body       | gap          | degree_preserving | connectome        |  0.0106 | -0.0017 |  0.026  |      5 |   9 | 0.3594 | nan      |       1      |
| sensorimotor        | gap          | degree_preserving | connectome        |  0.0667 |  0.0502 |  0.0848 |      9 |   9 | 0.0039 |   0.0117 |       1      |
| central_complex     | necessity    | core_dissolved    | sham_rewired      |  0.0042 |  0.0001 |  0.0085 |      6 |   9 | 0.1758 |   0.5273 |     nan      |
| central_complex_dio | necessity    | core_dissolved    | sham_rewired      |  0.0029 | -0.0012 |  0.0068 |      6 |   9 | 0.25   |   0.5273 |     nan      |
| sensorimotor        | necessity    | core_dissolved    | sham_rewired      |  0.0049 | -0.0013 |  0.0105 |      6 |   9 | 0.2031 |   0.5273 |     nan      |
| central_complex     | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0103 |  0.0048 |  0.0155 |      8 |   9 | 0.0117 |   0.0352 |     nan      |
| central_complex_dio | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0069 |  0.0005 |  0.0131 |      6 |   9 | 0.0977 |   0.0977 |     nan      |
| sensorimotor        | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0117 |  0.0056 |  0.0175 |      7 |   9 | 0.0195 |   0.0391 |     nan      |
| central_complex     | removal      | core_removed      | connectome        |  0.0018 | -0.0015 |  0.0056 |      5 |   9 | 0.4258 |   1      |       0.0361 |
| central_complex_dio | removal      | core_removed      | connectome        | -0.0008 | -0.0032 |  0.0017 |      3 |   9 | 0.6406 |   1      |      -0.0338 |
| mushroom_body       | removal      | core_removed      | connectome        | -0.0046 | -0.0132 |  0.0034 |      4 |   9 | 0.5703 | nan      |      -0.4296 |
| sensorimotor        | removal      | core_removed      | connectome        |  0.0013 | -0.0089 |  0.012  |      3 |   9 | 0.9102 |   1      |       0.0189 |
| central_complex     | rest         | core_kept         | connectome        |  0.0462 |  0.0345 |  0.0575 |      9 |   9 | 0.0039 |   0.0117 |       0.9248 |
| central_complex_dio | rest         | core_kept         | connectome        |  0.0187 |  0.0114 |  0.0257 |      9 |   9 | 0.0039 |   0.0117 |       0.7937 |
| mushroom_body       | rest         | core_kept         | connectome        |  0.0134 |  0.0003 |  0.03   |      6 |   9 | 0.1641 | nan      |       1.2621 |
| sensorimotor        | rest         | core_kept         | connectome        |  0.0604 |  0.0454 |  0.0778 |      9 |   9 | 0.0039 |   0.0117 |       0.9048 |
| central_complex     | sham         | sham_rewired      | connectome        |  0.0063 | -0.0001 |  0.0119 |      7 |   9 | 0.0977 |   0.1953 |       0.1267 |
| central_complex_dio | sham         | sham_rewired      | connectome        |  0.0024 | -0.002  |  0.0065 |      6 |   9 | 0.4258 |   0.4258 |       0.1026 |
| sensorimotor        | sham         | sham_rewired      | connectome        |  0.0479 |  0.0338 |  0.0627 |      9 |   9 | 0.0039 |   0.0117 |       0.7175 |
| central_complex     | sham_x5      | sham_rewired_x5   | connectome        |  0.0147 |  0.0096 |  0.0215 |      9 |   9 | 0.0039 |   0.0117 |       0.2952 |
| central_complex_dio | sham_x5      | sham_rewired_x5   | connectome        | -0.0004 | -0.0048 |  0.0043 |      5 |   9 | 1      |   1      |      -0.0153 |
| sensorimotor        | sham_x5      | sham_rewired_x5   | connectome        |  0.0424 |  0.0305 |  0.0553 |      9 |   9 | 0.0039 |   0.0117 |       0.6358 |
| central_complex     | sufficiency  | core_kept         | degree_preserving | -0.0038 | -0.0081 |  0.0006 |      2 |   9 | 0.1289 |   0.1289 |     nan      |
| central_complex_dio | sufficiency  | core_kept         | degree_preserving | -0.0049 | -0.007  | -0.003  |      0 |   9 | 0.0039 |   0.0117 |     nan      |
| mushroom_body       | sufficiency  | core_kept         | degree_preserving |  0.0028 | -0.0025 |  0.0087 |      5 |   9 | 0.5703 | nan      |     nan      |
| sensorimotor        | sufficiency  | core_kept         | degree_preserving | -0.0064 | -0.0084 | -0.004  |      1 |   9 | 0.0078 |   0.0156 |     nan      |

## Paired contrasts, subnet (accuracy difference; gap_closed = share of the all-rewired minus connectome gap)

| unit                     | contrast     | wiring            | reference         |    diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |   gap_closed |
|:-------------------------|:-------------|:------------------|:------------------|--------:|--------:|--------:|-------:|----:|-------:|---------:|-------------:|
| central_complex_1000     | arrangement  | core_shuffled     | connectome        |  0.0017 | -0.0066 |  0.0106 |      4 |   9 | 0.9375 |   1      |       0.0279 |
| central_complex_2000     | arrangement  | core_shuffled     | connectome        |  0.0061 | -0.0024 |  0.015  |      6 |   9 | 0.4062 |   1      |       0.1398 |
| central_complex_500      | arrangement  | core_shuffled     | connectome        |  0.0086 | -0.0005 |  0.0184 |      7 |   9 | 0.1289 |   0.9023 |       0.1888 |
| central_complex_dio_1000 | arrangement  | core_shuffled     | connectome        |  0.0036 | -0.0015 |  0.0086 |      6 |   9 | 0.1953 |   1      |       0.1295 |
| central_complex_dio_2000 | arrangement  | core_shuffled     | connectome        | -0.0018 | -0.0095 |  0.0062 |      2 |   9 | 0.5469 |   1      |      -0.0747 |
| central_complex_dio_500  | arrangement  | core_shuffled     | connectome        | -0.0037 | -0.0089 |  0.0008 |      2 |   9 | 0.1953 |   1      |      -0.1959 |
| mushroom_body_1000       | arrangement  | core_shuffled     | connectome        |  0.0154 |  0.0069 |  0.0248 |      8 |   9 | 0.0117 | nan      |     nan      |
| mushroom_body_2000       | arrangement  | core_shuffled     | connectome        |  0.0102 | -0.0014 |  0.0223 |      5 |   9 | 0.3594 | nan      |       0.8571 |
| mushroom_body_500        | arrangement  | core_shuffled     | connectome        |  0.0083 | -0.0019 |  0.0179 |      7 |   9 | 0.1289 | nan      |     nan      |
| sensorimotor_1000        | arrangement  | core_shuffled     | connectome        |  0.0263 |  0.014  |  0.0414 |      8 |   9 | 0.0078 |   0.0703 |       0.4241 |
| sensorimotor_2000        | arrangement  | core_shuffled     | connectome        | -0.0009 | -0.0086 |  0.0066 |      5 |   9 | 0.8438 |   1      |      -0.0324 |
| sensorimotor_500         | arrangement  | core_shuffled     | connectome        |  0.0328 |  0.0123 |  0.0537 |      7 |   9 | 0.0195 |   0.1562 |       0.2991 |
| central_complex_1000     | dissolved    | core_dissolved    | connectome        |  0.0104 |  0.0061 |  0.0148 |      9 |   9 | 0.0039 |   0.0352 |       0.1713 |
| central_complex_2000     | dissolved    | core_dissolved    | connectome        |  0.0094 |  0.0022 |  0.0176 |      7 |   9 | 0.0391 |   0.1641 |       0.2159 |
| central_complex_500      | dissolved    | core_dissolved    | connectome        |  0.0119 |  0.0037 |  0.0211 |      7 |   9 | 0.0312 |   0.1641 |       0.2619 |
| central_complex_dio_1000 | dissolved    | core_dissolved    | connectome        |  0.0083 |  0.0029 |  0.0132 |      8 |   9 | 0.0273 |   0.1641 |       0.2948 |
| central_complex_dio_2000 | dissolved    | core_dissolved    | connectome        |  0.0034 | -0.0025 |  0.0096 |      5 |   9 | 0.4258 |   0.6016 |       0.1429 |
| central_complex_dio_500  | dissolved    | core_dissolved    | connectome        |  0.0042 | -0.0059 |  0.0143 |      7 |   9 | 0.3008 |   0.6016 |       0.2245 |
| sensorimotor_1000        | dissolved    | core_dissolved    | connectome        |  0.0526 |  0.0281 |  0.0772 |      8 |   9 | 0.0117 |   0.082  |       0.8483 |
| sensorimotor_2000        | dissolved    | core_dissolved    | connectome        |  0.0106 |  0.0005 |  0.0188 |      7 |   9 | 0.1211 |   0.3633 |       0.373  |
| sensorimotor_500         | dissolved    | core_dissolved    | connectome        |  0.0952 |  0.0675 |  0.1226 |      9 |   9 | 0.0039 |   0.0352 |       0.8684 |
| central_complex_1000     | dissolved_x5 | core_dissolved_x5 | connectome        |  0.027  |  0.0177 |  0.0374 |      9 |   9 | 0.0039 |   0.0352 |       0.4442 |
| central_complex_2000     | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0299 |  0.0218 |  0.0385 |      9 |   9 | 0.0039 |   0.0352 |       0.6867 |
| central_complex_500      | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0181 |  0.0123 |  0.0243 |      9 |   9 | 0.0039 |   0.0352 |       0.3997 |
| central_complex_dio_1000 | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0095 |  0.001  |  0.0182 |      6 |   9 | 0.1211 |   0.2422 |       0.3388 |
| central_complex_dio_2000 | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0082 | -0      |  0.0162 |      7 |   9 | 0.0742 |   0.2227 |       0.3442 |
| central_complex_dio_500  | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0019 | -0.0114 |  0.0157 |      4 |   9 | 0.7656 |   0.7656 |       0.102  |
| sensorimotor_1000        | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0522 |  0.0327 |  0.0715 |      9 |   9 | 0.0039 |   0.0352 |       0.8408 |
| sensorimotor_2000        | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0145 |  0.0018 |  0.0256 |      7 |   9 | 0.0547 |   0.2188 |       0.5081 |
| sensorimotor_500         | dissolved_x5 | core_dissolved_x5 | connectome        |  0.0957 |  0.0691 |  0.1231 |      9 |   9 | 0.0039 |   0.0352 |       0.8726 |
| central_complex_1000     | gap          | degree_preserving | connectome        |  0.0608 |  0.0441 |  0.0769 |      9 |   9 | 0.0039 |   0.0352 |       1      |
| central_complex_2000     | gap          | degree_preserving | connectome        |  0.0436 |  0.0285 |  0.0584 |      9 |   9 | 0.0039 |   0.0352 |       1      |
| central_complex_500      | gap          | degree_preserving | connectome        |  0.0454 |  0.0269 |  0.065  |      8 |   9 | 0.0078 |   0.0352 |       1      |
| central_complex_dio_1000 | gap          | degree_preserving | connectome        |  0.028  |  0.0187 |  0.0367 |      9 |   9 | 0.0039 |   0.0352 |       1      |
| central_complex_dio_2000 | gap          | degree_preserving | connectome        |  0.0238 |  0.0169 |  0.0333 |      9 |   9 | 0.0039 |   0.0352 |       1      |
| central_complex_dio_500  | gap          | degree_preserving | connectome        |  0.0189 |  0.003  |  0.0366 |      6 |   9 | 0.0742 |   0.0742 |       1      |
| mushroom_body_1000       | gap          | degree_preserving | connectome        |  0.01   | -0.0062 |  0.0327 |      5 |   9 | 0.5703 | nan      |     nan      |
| mushroom_body_2000       | gap          | degree_preserving | connectome        |  0.0119 | -0.0096 |  0.0348 |      5 |   9 | 0.4961 | nan      |       1      |
| mushroom_body_500        | gap          | degree_preserving | connectome        |  0.01   | -0.0005 |  0.0211 |      5 |   9 | 0.1641 | nan      |     nan      |
| sensorimotor_1000        | gap          | degree_preserving | connectome        |  0.062  |  0.0429 |  0.0833 |      9 |   9 | 0.0039 |   0.0352 |       1      |
| sensorimotor_2000        | gap          | degree_preserving | connectome        |  0.0285 |  0.0174 |  0.0391 |      8 |   9 | 0.0078 |   0.0352 |       1      |
| sensorimotor_500         | gap          | degree_preserving | connectome        |  0.1096 |  0.0785 |  0.1438 |      9 |   9 | 0.0039 |   0.0352 |       1      |
| central_complex_1000     | necessity    | core_dissolved    | sham_rewired      |  0.0022 | -0.0012 |  0.0056 |      4 |   9 | 0.418  |   1      |     nan      |
| central_complex_2000     | necessity    | core_dissolved    | sham_rewired      |  0.0033 | -0.0022 |  0.0086 |      5 |   9 | 0.3594 |   1      |     nan      |
| central_complex_500      | necessity    | core_dissolved    | sham_rewired      |  0.0073 | -0.0019 |  0.0164 |      5 |   9 | 0.1797 |   1      |     nan      |
| central_complex_dio_1000 | necessity    | core_dissolved    | sham_rewired      |  0.0028 | -0.0041 |  0.0093 |      5 |   9 | 0.5195 |   1      |     nan      |
| central_complex_dio_2000 | necessity    | core_dissolved    | sham_rewired      |  0.0042 | -0.0032 |  0.0127 |      3 |   9 | 0.7422 |   1      |     nan      |
| central_complex_dio_500  | necessity    | core_dissolved    | sham_rewired      |  0.0016 | -0.0042 |  0.0071 |      6 |   9 | 0.4961 |   1      |     nan      |
| sensorimotor_1000        | necessity    | core_dissolved    | sham_rewired      |  0.0105 | -0.0055 |  0.0249 |      7 |   9 | 0.3594 |   1      |     nan      |
| sensorimotor_2000        | necessity    | core_dissolved    | sham_rewired      |  0.001  | -0.0046 |  0.0064 |      5 |   9 | 0.7344 |   1      |     nan      |
| sensorimotor_500         | necessity    | core_dissolved    | sham_rewired      |  0.0033 | -0.0041 |  0.0108 |      5 |   9 | 0.4961 |   1      |     nan      |
| central_complex_1000     | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.006  | -0      |  0.0123 |      6 |   9 | 0.25   |   0.75   |     nan      |
| central_complex_2000     | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0236 |  0.014  |  0.0332 |      9 |   9 | 0.0039 |   0.0352 |     nan      |
| central_complex_500      | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0012 | -0.006  |  0.0079 |      5 |   9 | 0.8086 |   1      |     nan      |
| central_complex_dio_1000 | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0112 |  0.0033 |  0.0186 |      7 |   9 | 0.0391 |   0.2734 |     nan      |
| central_complex_dio_2000 | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0128 |  0.0021 |  0.0228 |      7 |   9 | 0.0742 |   0.3281 |     nan      |
| central_complex_dio_500  | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   | -0.0033 | -0.0109 |  0.0045 |      3 |   9 | 0.5703 |   1      |     nan      |
| sensorimotor_1000        | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.012  |  0.001  |  0.0222 |      7 |   9 | 0.0586 |   0.3281 |     nan      |
| sensorimotor_2000        | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0154 |  0.0059 |  0.0242 |      7 |   9 | 0.0195 |   0.1562 |     nan      |
| sensorimotor_500         | necessity_x5 | core_dissolved_x5 | sham_rewired_x5   |  0.0076 |  0.0025 |  0.0128 |      6 |   9 | 0.0547 |   0.3281 |     nan      |
| central_complex_1000     | removal      | core_removed      | connectome        | -0.0025 | -0.0086 |  0.0044 |      3 |   9 | 0.5703 |   1      |      -0.0406 |
| central_complex_2000     | removal      | core_removed      | connectome        |  0.001  | -0.0068 |  0.009  |      5 |   9 | 0.9102 |   1      |       0.023  |
| central_complex_500      | removal      | core_removed      | connectome        |  0.0069 | -0.0012 |  0.0132 |      7 |   9 | 0.1953 |   1      |       0.1514 |
| central_complex_dio_1000 | removal      | core_removed      | connectome        |  0.0019 | -0.0066 |  0.0095 |      6 |   9 | 0.7344 |   1      |       0.0661 |
| central_complex_dio_2000 | removal      | core_removed      | connectome        |  0.0019 | -0.0036 |  0.0069 |      6 |   9 | 0.9102 |   1      |       0.0779 |
| central_complex_dio_500  | removal      | core_removed      | connectome        | -0.0061 | -0.0108 | -0.0005 |      2 |   9 | 0.0352 |   0.3164 |      -0.3224 |
| mushroom_body_1000       | removal      | core_removed      | connectome        |  0.0015 | -0.0119 |  0.0136 |      5 |   9 | 0.6523 | nan      |     nan      |
| mushroom_body_2000       | removal      | core_removed      | connectome        | -0.0126 | -0.0304 |  0.0029 |      4 |   9 | 0.25   | nan      |      -1.0584 |
| mushroom_body_500        | removal      | core_removed      | connectome        | -0.0025 | -0.015  |  0.0087 |      3 |   9 | 0.8438 | nan      |     nan      |
| sensorimotor_1000        | removal      | core_removed      | connectome        |  0.0092 | -0.0076 |  0.0265 |      5 |   9 | 0.4609 |   1      |       0.148  |
| sensorimotor_2000        | removal      | core_removed      | connectome        |  0.0015 | -0.006  |  0.0087 |      5 |   9 | 0.7344 |   1      |       0.0514 |
| sensorimotor_500         | removal      | core_removed      | connectome        | -0.0069 | -0.0247 |  0.0123 |      4 |   9 | 0.3594 |   1      |      -0.0626 |
| central_complex_1000     | rest         | core_kept         | connectome        |  0.0584 |  0.0388 |  0.0776 |      9 |   9 | 0.0039 |   0.0352 |       0.9607 |
| central_complex_2000     | rest         | core_kept         | connectome        |  0.0353 |  0.0229 |  0.0488 |      9 |   9 | 0.0039 |   0.0352 |       0.8088 |
| central_complex_500      | rest         | core_kept         | connectome        |  0.0448 |  0.0349 |  0.0529 |      9 |   9 | 0.0039 |   0.0352 |       0.9881 |
| central_complex_dio_1000 | rest         | core_kept         | connectome        |  0.0275 |  0.0155 |  0.0391 |      8 |   9 | 0.0078 |   0.0352 |       0.9835 |
| central_complex_dio_2000 | rest         | core_kept         | connectome        |  0.0167 |  0.0107 |  0.0238 |      9 |   9 | 0.0039 |   0.0352 |       0.7013 |
| central_complex_dio_500  | rest         | core_kept         | connectome        |  0.0119 | -0.0015 |  0.0255 |      6 |   9 | 0.2031 |   0.2031 |       0.6286 |
| mushroom_body_1000       | rest         | core_kept         | connectome        |  0.0128 | -0.0038 |  0.0337 |      5 |   9 | 0.3008 | nan      |     nan      |
| mushroom_body_2000       | rest         | core_kept         | connectome        |  0.0183 | -0.0013 |  0.0397 |      6 |   9 | 0.1641 | nan      |       1.539  |
| mushroom_body_500        | rest         | core_kept         | connectome        |  0.009  | -0.0052 |  0.0225 |      5 |   9 | 0.3125 | nan      |     nan      |
| sensorimotor_1000        | rest         | core_kept         | connectome        |  0.0555 |  0.0356 |  0.0762 |      9 |   9 | 0.0039 |   0.0352 |       0.8943 |
| sensorimotor_2000        | rest         | core_kept         | connectome        |  0.0227 |  0.0091 |  0.0351 |      8 |   9 | 0.0195 |   0.0391 |       0.7946 |
| sensorimotor_500         | rest         | core_kept         | connectome        |  0.103  |  0.0734 |  0.1361 |      9 |   9 | 0.0039 |   0.0352 |       0.9395 |
| central_complex_1000     | sham         | sham_rewired      | connectome        |  0.0083 |  0.0032 |  0.0134 |      8 |   9 | 0.0391 |   0.2734 |       0.1358 |
| central_complex_2000     | sham         | sham_rewired      | connectome        |  0.0061 | -0.0025 |  0.0147 |      6 |   9 | 0.1562 |   0.7812 |       0.1398 |
| central_complex_500      | sham         | sham_rewired      | connectome        |  0.0046 | -0.0073 |  0.0133 |      7 |   9 | 0.168  |   0.7812 |       0.102  |
| central_complex_dio_1000 | sham         | sham_rewired      | connectome        |  0.0055 | -0.0011 |  0.0117 |      7 |   9 | 0.1641 |   0.7812 |       0.1956 |
| central_complex_dio_2000 | sham         | sham_rewired      | connectome        | -0.0008 | -0.0069 |  0.0059 |      4 |   9 | 0.8203 |   1      |      -0.0357 |
| central_complex_dio_500  | sham         | sham_rewired      | connectome        |  0.0026 | -0.0079 |  0.0127 |      6 |   9 | 0.7344 |   1      |       0.1388 |
| sensorimotor_1000        | sham         | sham_rewired      | connectome        |  0.0421 |  0.0296 |  0.0578 |      9 |   9 | 0.0039 |   0.0352 |       0.6791 |
| sensorimotor_2000        | sham         | sham_rewired      | connectome        |  0.0096 |  0.0023 |  0.0161 |      6 |   9 | 0.0547 |   0.3281 |       0.3378 |
| sensorimotor_500         | sham         | sham_rewired      | connectome        |  0.0919 |  0.0623 |  0.1251 |      9 |   9 | 0.0039 |   0.0352 |       0.8381 |
| central_complex_1000     | sham_x5      | sham_rewired_x5   | connectome        |  0.021  |  0.0113 |  0.0306 |      8 |   9 | 0.0078 |   0.0469 |       0.3452 |
| central_complex_2000     | sham_x5      | sham_rewired_x5   | connectome        |  0.0063 | -0.0031 |  0.0195 |      5 |   9 | 0.4961 |   1      |       0.1451 |
| central_complex_500      | sham_x5      | sham_rewired_x5   | connectome        |  0.0169 |  0.0126 |  0.0215 |      9 |   9 | 0.0039 |   0.0352 |       0.3724 |
| central_complex_dio_1000 | sham_x5      | sham_rewired_x5   | connectome        | -0.0017 | -0.0096 |  0.0063 |      4 |   9 | 0.7617 |   1      |      -0.0606 |
| central_complex_dio_2000 | sham_x5      | sham_rewired_x5   | connectome        | -0.0046 | -0.0116 |  0.0028 |      2 |   9 | 0.3125 |   1      |      -0.1948 |
| central_complex_dio_500  | sham_x5      | sham_rewired_x5   | connectome        |  0.0052 | -0.006  |  0.0173 |      5 |   9 | 0.4258 |   1      |       0.2776 |
| sensorimotor_1000        | sham_x5      | sham_rewired_x5   | connectome        |  0.0401 |  0.0251 |  0.0559 |      9 |   9 | 0.0039 |   0.0352 |       0.6468 |
| sensorimotor_2000        | sham_x5      | sham_rewired_x5   | connectome        | -0.0009 | -0.009  |  0.0062 |      5 |   9 | 1      |   1      |      -0.0324 |
| sensorimotor_500         | sham_x5      | sham_rewired_x5   | connectome        |  0.0881 |  0.0623 |  0.1137 |      9 |   9 | 0.0039 |   0.0352 |       0.8037 |
| central_complex_1000     | sufficiency  | core_kept         | degree_preserving | -0.0024 | -0.0083 |  0.0029 |      4 |   9 | 0.5469 |   1      |     nan      |
| central_complex_2000     | sufficiency  | core_kept         | degree_preserving | -0.0083 | -0.0141 | -0.0025 |      2 |   9 | 0.0547 |   0.3828 |     nan      |
| central_complex_500      | sufficiency  | core_kept         | degree_preserving | -0.0005 | -0.0142 |  0.0128 |      4 |   9 | 0.9102 |   1      |     nan      |
| central_complex_dio_1000 | sufficiency  | core_kept         | degree_preserving | -0.0005 | -0.0073 |  0.0057 |      5 |   9 | 0.8203 |   1      |     nan      |
| central_complex_dio_2000 | sufficiency  | core_kept         | degree_preserving | -0.0071 | -0.0108 | -0.0032 |      2 |   9 | 0.0156 |   0.1406 |     nan      |
| central_complex_dio_500  | sufficiency  | core_kept         | degree_preserving | -0.007  | -0.017  |  0.004  |      2 |   9 | 0.1641 |   0.6562 |     nan      |
| mushroom_body_1000       | sufficiency  | core_kept         | degree_preserving |  0.0029 | -0.0051 |  0.0115 |      5 |   9 | 0.7344 | nan      |     nan      |
| mushroom_body_2000       | sufficiency  | core_kept         | degree_preserving |  0.0064 | -0.009  |  0.0211 |      5 |   9 | 0.4609 | nan      |     nan      |
| mushroom_body_500        | sufficiency  | core_kept         | degree_preserving | -0.0009 | -0.0127 |  0.0112 |      4 |   9 | 0.9102 | nan      |     nan      |
| sensorimotor_1000        | sufficiency  | core_kept         | degree_preserving | -0.0066 | -0.0121 | -0.0003 |      1 |   9 | 0.0547 |   0.3828 |     nan      |
| sensorimotor_2000        | sufficiency  | core_kept         | degree_preserving | -0.0059 | -0.0113 |  0.0006 |      2 |   9 | 0.1289 |   0.6445 |     nan      |
| sensorimotor_500         | sufficiency  | core_kept         | degree_preserving | -0.0066 | -0.0112 | -0.0022 |      2 |   9 | 0.0273 |   0.2188 |     nan      |

## Dynamics at each wiring's tuned hyperparameters

|                                                   |   rho |   eff_radius |   active_frac |   pr_all |   pr_out |   pr_feat |   mc_out |   lead_neff |   top10_neff |
|:--------------------------------------------------|------:|-------------:|--------------:|---------:|---------:|----------:|---------:|------------:|-------------:|
| ('central_complex_1000', 'connectome')            | 0.922 |        5.547 |         0.641 |    4.54  |    6.739 |     5.339 |    4.94  |       0.028 |        0.044 |
| ('central_complex_1000', 'core_dissolved')        | 1.013 |        4.184 |         0.762 |    3.302 |    6.041 |     4.159 |    4.463 |       0.098 |        0.059 |
| ('central_complex_1000', 'core_dissolved_x5')     | 1.007 |        2.68  |         0.868 |    3.566 |    6.403 |     4.328 |    4.271 |       0.038 |        0.072 |
| ('central_complex_1000', 'core_kept')             | 1.359 |        8.175 |         0.991 |    8.679 |    9.516 |     8.496 |    2.634 |       0.028 |        0.085 |
| ('central_complex_1000', 'core_removed')          | 0.876 |        3.938 |         0.67  |    2.772 |    6.333 |     4.173 |    4.555 |       0.098 |        0.046 |
| ('central_complex_1000', 'core_shuffled')         | 1.1   |        4.496 |         0.704 |    2.742 |    5.997 |     4.242 |    4.239 |       0.076 |        0.047 |
| ('central_complex_1000', 'degree_preserving')     | 1.372 |        1.582 |         0.99  |    7.27  |    8.893 |     7.267 |    2.387 |       0.211 |        0.254 |
| ('central_complex_1000', 'sham_rewired')          | 1.057 |        6.361 |         0.734 |    4.725 |    7.079 |     5.149 |    4.832 |       0.028 |        0.045 |
| ('central_complex_1000', 'sham_rewired_x5')       | 1.202 |        7.233 |         0.828 |    5.759 |    7.765 |     6.304 |    4.449 |       0.028 |        0.037 |
| ('central_complex_2000', 'connectome')            | 0.672 |        5.073 |         0.685 |    6.401 |    8.071 |     6.075 |    5.118 |       0.014 |        0.026 |
| ('central_complex_2000', 'core_dissolved')        | 0.783 |        3.824 |         0.824 |    6.43  |    8.196 |     6.289 |    5.142 |       0.034 |        0.034 |
| ('central_complex_2000', 'core_dissolved_x5')     | 1.013 |        3.081 |         0.945 |    7.073 |    8.192 |     6.209 |    5.006 |       0.029 |        0.061 |
| ('central_complex_2000', 'core_kept')             | 1.322 |        9.978 |         0.973 |    8.568 |    9.214 |     7.12  |    3.633 |       0.014 |        0.021 |
| ('central_complex_2000', 'core_removed')          | 0.691 |        3.763 |         0.691 |    7.829 |    8.34  |     6.316 |    4.432 |       0.029 |        0.025 |
| ('central_complex_2000', 'core_shuffled')         | 0.783 |        3.846 |         0.727 |    7.442 |    8.651 |     6.828 |    4.33  |       0.025 |        0.025 |
| ('central_complex_2000', 'degree_preserving')     | 1.343 |        1.642 |         0.984 |    9.055 |    9.181 |     7.667 |    1.152 |       0.239 |        0.244 |
| ('central_complex_2000', 'sham_rewired')          | 0.744 |        5.619 |         0.756 |    6.926 |    8.412 |     6.007 |    5.642 |       0.014 |        0.024 |
| ('central_complex_2000', 'sham_rewired_x5')       | 1.037 |        7.828 |         0.823 |    6.069 |    7.461 |     5.054 |    4.997 |       0.014 |        0.021 |
| ('central_complex_500', 'connectome')             | 1.074 |        5.776 |         0.648 |    3.78  |    6.311 |     5.277 |    5.011 |       0.057 |        0.064 |
| ('central_complex_500', 'core_dissolved')         | 0.961 |        3.562 |         0.704 |    3.522 |    6.279 |     5.087 |    4.819 |       0.145 |        0.067 |
| ('central_complex_500', 'core_dissolved_x5')      | 0.715 |        2.375 |         0.687 |    4.789 |    6.368 |     5.293 |    4.464 |       0.062 |        0.06  |
| ('central_complex_500', 'core_kept')              | 1.398 |        7.546 |         0.972 |    5.893 |    6.776 |     5.595 |    3.007 |       0.053 |        0.224 |
| ('central_complex_500', 'core_removed')           | 1.041 |        4.151 |         0.671 |    3.187 |    6.007 |     4.866 |    4.835 |       0.161 |        0.062 |
| ('central_complex_500', 'core_shuffled')          | 1.18  |        5.19  |         0.677 |    3.306 |    6.049 |     4.738 |    4.665 |       0.214 |        0.081 |
| ('central_complex_500', 'degree_preserving')      | 1.274 |        1.61  |         0.945 |    6.75  |    7.423 |     6.133 |    3.161 |       0.227 |        0.274 |
| ('central_complex_500', 'sham_rewired')           | 1.119 |        6.014 |         0.71  |    3.585 |    6.066 |     5.12  |    5.091 |       0.056 |        0.063 |
| ('central_complex_500', 'sham_rewired_x5')        | 0.946 |        5.086 |         0.711 |    3.702 |    6.584 |     5.652 |    4.718 |       0.056 |        0.063 |
| ('central_complex_dio_1000', 'connectome')        | 0.539 |        3.241 |         0.449 |    5.698 |    3.905 |     3.677 |    4.13  |       0.028 |        0.044 |
| ('central_complex_dio_1000', 'core_dissolved')    | 0.585 |        2.418 |         0.541 |    5.757 |    4.148 |     3.712 |    3.889 |       0.097 |        0.057 |
| ('central_complex_dio_1000', 'core_dissolved_x5') | 0.643 |        1.762 |         0.679 |    5.902 |    3.56  |     3.134 |    3.868 |       0.031 |        0.086 |
| ('central_complex_dio_1000', 'core_kept')         | 1.115 |        6.705 |         0.942 |    8.275 |    6.133 |     5.335 |    3.218 |       0.028 |        0.085 |
| ('central_complex_dio_1000', 'core_removed')      | 0.533 |        2.398 |         0.482 |    5.638 |    3.343 |     3.143 |    3.821 |       0.098 |        0.046 |
| ('central_complex_dio_1000', 'core_shuffled')     | 0.541 |        2.21  |         0.484 |    5.32  |    3.667 |     3.175 |    3.573 |       0.076 |        0.047 |
| ('central_complex_dio_1000', 'sham_rewired')      | 0.646 |        3.888 |         0.563 |    5.698 |    4.41  |     3.793 |    4.526 |       0.028 |        0.044 |
| ('central_complex_dio_1000', 'sham_rewired_x5')   | 0.706 |        4.246 |         0.613 |    5.744 |    4.306 |     3.708 |    4.342 |       0.028 |        0.036 |
| ('central_complex_dio_2000', 'connectome')        | 0.493 |        3.718 |         0.505 |    7.515 |    4.541 |     3.962 |    4.738 |       0.014 |        0.026 |
| ('central_complex_dio_2000', 'core_dissolved')    | 0.531 |        2.591 |         0.615 |    6.854 |    4.319 |     3.71  |    4.702 |       0.034 |        0.032 |
| ('central_complex_dio_2000', 'core_dissolved_x5') | 0.787 |        2.299 |         0.83  |    6.155 |    4.286 |     3.516 |    4.888 |       0.036 |        0.05  |
| ('central_complex_dio_2000', 'core_kept')         | 1.089 |        8.218 |         0.92  |    9.006 |    8.238 |     6.326 |    3.705 |       0.014 |        0.021 |
| ('central_complex_dio_2000', 'core_removed')      | 0.524 |        2.855 |         0.552 |    6.964 |    4.328 |     3.54  |    4.51  |       0.029 |        0.025 |
| ('central_complex_dio_2000', 'core_shuffled')     | 0.53  |        2.597 |         0.561 |    6.728 |    4.58  |     3.83  |    4.645 |       0.025 |        0.025 |
| ('central_complex_dio_2000', 'sham_rewired')      | 0.519 |        3.913 |         0.579 |    7.569 |    4.684 |     3.954 |    5.171 |       0.014 |        0.024 |
| ('central_complex_dio_2000', 'sham_rewired_x5')   | 0.674 |        5.088 |         0.626 |    6.358 |    4.58  |     3.836 |    4.842 |       0.014 |        0.021 |
| ('central_complex_dio_500', 'connectome')         | 0.617 |        3.316 |         0.423 |    5.463 |    2.296 |     2.078 |    3.86  |       0.057 |        0.064 |
| ('central_complex_dio_500', 'core_dissolved')     | 0.531 |        1.972 |         0.429 |    5.883 |    2.294 |     2.094 |    3.584 |       0.145 |        0.065 |
| ('central_complex_dio_500', 'core_dissolved_x5')  | 0.552 |        1.675 |         0.478 |    5.387 |    2.084 |     2.002 |    3.426 |       0.063 |        0.054 |
| ('central_complex_dio_500', 'core_kept')          | 0.948 |        5.118 |         0.799 |    6.413 |    3.706 |     3.594 |    2.873 |       0.053 |        0.224 |
| ('central_complex_dio_500', 'core_removed')       | 0.563 |        2.245 |         0.435 |    5.253 |    2.292 |     2.148 |    3.593 |       0.161 |        0.062 |
| ('central_complex_dio_500', 'core_shuffled')      | 0.496 |        2.186 |         0.398 |    5.498 |    2.643 |     2.511 |    3.314 |       0.214 |        0.081 |
| ('central_complex_dio_500', 'sham_rewired')       | 0.52  |        2.798 |         0.411 |    5.732 |    2.493 |     2.278 |    3.551 |       0.056 |        0.063 |
| ('central_complex_dio_500', 'sham_rewired_x5')    | 0.474 |        2.548 |         0.411 |    6.308 |    2.46  |     2.44  |    3.207 |       0.056 |        0.065 |
| ('mushroom_body_1000', 'connectome')              | 0.604 |        2.506 |         0.529 |    4.105 |    4.266 |     3.126 |    2.788 |       0.006 |        0.01  |
| ('mushroom_body_1000', 'core_kept')               | 0.878 |        3.651 |         0.674 |    3.75  |    4.11  |     2.934 |    2.834 |       0.007 |        0.008 |
| ('mushroom_body_1000', 'core_removed')            | 0.476 |        2.024 |         0.473 |    4.805 |    4.918 |     3.647 |    2.181 |       0.024 |        0.01  |
| ('mushroom_body_1000', 'core_shuffled')           | 0.472 |        1.494 |         0.34  |    6.09  |    6.431 |     4.435 |    3.114 |       0.025 |        0.021 |
| ('mushroom_body_1000', 'degree_preserving')       | 1.554 |        4.314 |         0.795 |    3.589 |    4.046 |     2.817 |    1.891 |       0.065 |        0.048 |
| ('mushroom_body_2000', 'connectome')              | 0.467 |        2.39  |         0.426 |    5.524 |    5.014 |     3.294 |    2.748 |       0.003 |        0.006 |
| ('mushroom_body_2000', 'core_kept')               | 1.102 |        5.637 |         0.677 |    4.203 |    3.919 |     2.838 |    2.274 |       0.003 |        0.004 |
| ('mushroom_body_2000', 'core_removed')            | 0.504 |        2.742 |         0.515 |    4.103 |    3.336 |     2.372 |    2.04  |       0.013 |        0.007 |
| ('mushroom_body_2000', 'core_shuffled')           | 0.444 |        2.038 |         0.447 |    5.342 |    4.909 |     3.583 |    2.882 |       0.008 |        0.007 |
| ('mushroom_body_2000', 'degree_preserving')       | 1.276 |        4.934 |         0.781 |    3.506 |    3.415 |     2.499 |    1.822 |       0.01  |        0.009 |
| ('mushroom_body_500', 'connectome')               | 0.726 |        2.394 |         0.45  |    4.918 |    4.756 |     3.5   |    3.122 |       0.013 |        0.019 |
| ('mushroom_body_500', 'core_kept')                | 0.789 |        2.617 |         0.591 |    5.326 |    5.471 |     4.455 |    3.677 |       0.013 |        0.024 |
| ('mushroom_body_500', 'core_removed')             | 0.62  |        1.942 |         0.418 |    4.747 |    4.53  |     3.417 |    2.559 |       0.018 |        0.019 |
| ('mushroom_body_500', 'core_shuffled')            | 0.681 |        1.715 |         0.383 |    5.4   |    5.266 |     3.901 |    3.248 |       0.026 |        0.032 |
| ('mushroom_body_500', 'degree_preserving')        | 0.794 |        1.466 |         0.684 |    4.412 |    4.536 |     3.479 |    2.997 |       0.056 |        0.065 |
| ('sensorimotor_1000', 'connectome')               | 0.787 |        2.808 |         0.225 |    8.016 |    2.514 |     2.257 |    1.976 |       0.016 |        0.023 |
| ('sensorimotor_1000', 'core_dissolved')           | 0.776 |        1.583 |         0.462 |    7.977 |    3.361 |     2.902 |    2.788 |       0.042 |        0.051 |
| ('sensorimotor_1000', 'core_dissolved_x5')        | 0.796 |        1.156 |         0.512 |    7.918 |    4.042 |     3.585 |    2.531 |       0.12  |        0.089 |
| ('sensorimotor_1000', 'core_kept')                | 0.952 |        3.398 |         0.48  |    8.632 |    3.473 |     2.871 |    2.706 |       0.016 |        0.019 |
| ('sensorimotor_1000', 'core_removed')             | 0.906 |        2.274 |         0.153 |    7.186 |    1.36  |     1.315 |    1.835 |       0.028 |        0.032 |
| ('sensorimotor_1000', 'core_shuffled')            | 0.83  |        3.17  |         0.21  |    7.52  |    2.249 |     2.05  |    2.265 |       0.013 |        0.023 |
| ('sensorimotor_1000', 'degree_preserving')        | 1.063 |        1.272 |         0.751 |    8.826 |    6.014 |     4.789 |    2.842 |       0.115 |        0.136 |
| ('sensorimotor_1000', 'sham_rewired')             | 0.552 |        1.97  |         0.178 |    7.697 |    2.465 |     2.272 |    2.079 |       0.016 |        0.02  |
| ('sensorimotor_1000', 'sham_rewired_x5')          | 0.572 |        2.042 |         0.175 |    7.757 |    2.496 |     2.359 |    2.102 |       0.016 |        0.016 |
| ('sensorimotor_2000', 'connectome')               | 0.522 |        1.882 |         0.188 |    6.827 |    2.574 |     2.303 |    2.121 |       0.01  |        0.012 |
| ('sensorimotor_2000', 'core_dissolved')           | 0.883 |        2.306 |         0.55  |    8.313 |    3.636 |     3.014 |    3.187 |       0.022 |        0.022 |
| ('sensorimotor_2000', 'core_dissolved_x5')        | 0.878 |        1.487 |         0.616 |    9.685 |    5.472 |     4.638 |    3.153 |       0.104 |        0.069 |
| ('sensorimotor_2000', 'core_kept')                | 0.944 |        3.4   |         0.554 |    5.116 |    3.429 |     2.871 |    2.618 |       0.011 |        0.011 |
| ('sensorimotor_2000', 'core_removed')             | 0.798 |        2.456 |         0.226 |    7.766 |    2.328 |     1.939 |    2.456 |       0.019 |        0.01  |
| ('sensorimotor_2000', 'core_shuffled')            | 0.778 |        2.354 |         0.224 |    8.405 |    2.856 |     2.436 |    2.807 |       0.014 |        0.011 |
| ('sensorimotor_2000', 'degree_preserving')        | 1.046 |        1.214 |         0.754 |   10.623 |    8.052 |     6.563 |    3.028 |       0.074 |        0.118 |
| ('sensorimotor_2000', 'sham_rewired')             | 0.643 |        2.315 |         0.256 |    6.428 |    2.447 |     2.123 |    2.389 |       0.011 |        0.011 |
| ('sensorimotor_2000', 'sham_rewired_x5')          | 0.678 |        2.442 |         0.26  |    6.274 |    2.575 |     2.289 |    2.615 |       0.01  |        0.012 |
| ('sensorimotor_500', 'connectome')                | 0.678 |        2.363 |         0.201 |    7.689 |    1.878 |     1.809 |    1.376 |       0.027 |        0.034 |
| ('sensorimotor_500', 'core_dissolved')            | 0.615 |        0.936 |         0.319 |    6.876 |    3.311 |     3.05  |    2.117 |       0.047 |        0.079 |
| ('sensorimotor_500', 'core_dissolved_x5')         | 0.711 |        0.968 |         0.379 |    7.452 |    3.521 |     3.159 |    2.478 |       0.089 |        0.123 |
| ('sensorimotor_500', 'core_kept')                 | 1.024 |        3.56  |         0.542 |    8.062 |    3.951 |     3.366 |    2.087 |       0.026 |        0.032 |
| ('sensorimotor_500', 'core_removed')              | 1.146 |        1.978 |         0.19  |    7.013 |    1.377 |     1.329 |    1.352 |       0.013 |        0.061 |
| ('sensorimotor_500', 'core_shuffled')             | 0.863 |        2.651 |         0.193 |    6.782 |    1.574 |     1.484 |    1.823 |       0.025 |        0.045 |
| ('sensorimotor_500', 'degree_preserving')         | 1.017 |        1.18  |         0.641 |    7.628 |    4.901 |     4.143 |    3.132 |       0.119 |        0.159 |
| ('sensorimotor_500', 'sham_rewired')              | 0.752 |        2.62  |         0.245 |    7.518 |    2.278 |     2.072 |    1.596 |       0.027 |        0.033 |
| ('sensorimotor_500', 'sham_rewired_x5')           | 0.67  |        2.334 |         0.207 |    7.343 |    2.56  |     2.378 |    1.783 |       0.027 |        0.029 |

## Graph statistics (core = the connectome's own top-10% set)

|                                                   |   n_core |   core_in_input |   core_in_output |   core_edges |   core_rel_density |   core_reciprocity |   core_weight_share |   edges_moved |   unit_radius_fro |   hops_in_out |   direct_in_out |
|:--------------------------------------------------|---------:|----------------:|-----------------:|-------------:|-------------------:|-------------------:|--------------------:|--------------:|------------------:|--------------:|----------------:|
| ('sensorimotor_500', 'connectome')                |       50 |            0.44 |            0.02  |     1186     |              8.356 |              0.89  |               0.275 |         0     |             3.486 |         3.776 |           0     |
| ('sensorimotor_500', 'sham_rewired')              |       50 |            0.44 |            0.02  |     1186     |              8.356 |              0.89  |               0.275 |         0.138 |             3.485 |         2.781 |           0     |
| ('sensorimotor_500', 'core_shuffled')             |       50 |            0.44 |            0.02  |     1186     |              8.356 |              0.668 |               0.275 |         0.025 |             3.074 |         3.433 |           0.02  |
| ('sensorimotor_500', 'core_kept')                 |       50 |            0.44 |            0.02  |     1186     |              8.356 |              0.89  |               0.275 |         0.812 |             3.476 |         2.22  |           0.843 |
| ('sensorimotor_500', 'core_removed')              |       50 |            0.44 |            0.02  |        0     |              0     |              0     |               0     |         0.084 |             1.725 |         4.404 |           0     |
| ('sensorimotor_500', 'core_dissolved')            |       50 |            0.44 |            0.02  |      200.667 |              1.414 |              0.156 |               0.024 |         0.139 |             1.529 |         2.332 |           0     |
| ('sensorimotor_500', 'sham_rewired_x5')           |       50 |            0.44 |            0.02  |     1186     |              8.356 |              0.89  |               0.275 |         0.178 |             3.481 |         2.715 |           0     |
| ('sensorimotor_500', 'core_dissolved_x5')         |       50 |            0.44 |            0.02  |      203     |              1.43  |              0.157 |               0.024 |         0.173 |             1.357 |         2.329 |           0     |
| ('sensorimotor_500', 'degree_preserving')         |       50 |            0.44 |            0.02  |      200.667 |              1.414 |              0.129 |               0.041 |         0.889 |             1.162 |         2.132 |           0.903 |
| ('sensorimotor_1000', 'connectome')               |      100 |            0.62 |            0.015 |     2941     |              8.095 |              0.838 |               0.187 |         0     |             3.568 |         3.657 |           0.015 |
| ('sensorimotor_1000', 'sham_rewired')             |      100 |            0.62 |            0.015 |     2941     |              8.095 |              0.838 |               0.187 |         0.142 |             3.569 |         2.945 |           0.015 |
| ('sensorimotor_1000', 'core_shuffled')            |      100 |            0.62 |            0.015 |     2941     |              8.095 |              0.551 |               0.187 |         0.031 |             3.82  |         3.375 |           0.023 |
| ('sensorimotor_1000', 'core_kept')                |      100 |            0.62 |            0.015 |     2941     |              8.095 |              0.838 |               0.187 |         0.843 |             3.57  |         2.536 |           0.608 |
| ('sensorimotor_1000', 'core_removed')             |      100 |            0.62 |            0.015 |        0     |              0     |              0     |               0     |         0.081 |             2.512 |         4.185 |           0.01  |
| ('sensorimotor_1000', 'core_dissolved')           |      100 |            0.62 |            0.015 |      356.333 |              0.981 |              0.094 |               0.017 |         0.142 |             2.047 |         2.346 |           0.015 |
| ('sensorimotor_1000', 'sham_rewired_x5')          |      100 |            0.62 |            0.015 |     2941     |              8.095 |              0.838 |               0.187 |         0.193 |             3.569 |         2.905 |           0.015 |
| ('sensorimotor_1000', 'core_dissolved_x5')        |      100 |            0.62 |            0.015 |      357.667 |              0.984 |              0.093 |               0.014 |         0.188 |             1.453 |         2.34  |           0.015 |
| ('sensorimotor_1000', 'degree_preserving')        |      100 |            0.62 |            0.015 |      356.333 |              0.981 |              0.075 |               0.021 |         0.925 |             1.197 |         2.27  |           0.913 |
| ('sensorimotor_2000', 'connectome')               |      200 |            0.67 |            0.012 |     6816     |              7.232 |              0.774 |               0.139 |         0     |             3.603 |         3.571 |           0.102 |
| ('sensorimotor_2000', 'sham_rewired')             |      200 |            0.67 |            0.013 |     6816     |              7.232 |              0.774 |               0.139 |         0.129 |             3.603 |         3.062 |           0.102 |
| ('sensorimotor_2000', 'core_shuffled')            |      200 |            0.67 |            0.013 |     6816     |              7.232 |              0.429 |               0.139 |         0.038 |             3.022 |         3.243 |           0.107 |
| ('sensorimotor_2000', 'core_kept')                |      200 |            0.67 |            0.013 |     6816     |              7.232 |              0.774 |               0.139 |         0.875 |             3.6   |         2.705 |           0.588 |
| ('sensorimotor_2000', 'core_removed')             |      200 |            0.67 |            0.013 |        0     |              0     |              0     |               0     |         0.072 |             3.077 |         3.571 |           0.1   |
| ('sensorimotor_2000', 'core_dissolved')           |      200 |            0.67 |            0.013 |      727.333 |              0.772 |              0.073 |               0.009 |         0.129 |             2.603 |         2.411 |           0.102 |
| ('sensorimotor_2000', 'sham_rewired_x5')          |      200 |            0.67 |            0.013 |     6816     |              7.232 |              0.774 |               0.139 |         0.206 |             3.602 |         2.962 |           0.102 |
| ('sensorimotor_2000', 'core_dissolved_x5')        |      200 |            0.67 |            0.013 |      733     |              0.778 |              0.07  |               0.01  |         0.197 |             1.697 |         2.399 |           0.102 |
| ('sensorimotor_2000', 'degree_preserving')        |      200 |            0.67 |            0.013 |      727.333 |              0.772 |              0.043 |               0.015 |         0.948 |             1.162 |         2.378 |           0.919 |
| ('central_complex_500', 'connectome')             |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0     |             5.378 |         2.455 |           0.92  |
| ('central_complex_500', 'sham_rewired')           |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0.046 |             5.377 |         2.342 |           0.92  |
| ('central_complex_500', 'core_shuffled')          |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.597 |               0.119 |         0.014 |             4.402 |         2.452 |           0.92  |
| ('central_complex_500', 'core_kept')              |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0.72  |             5.397 |         2.143 |           0.807 |
| ('central_complex_500', 'core_removed')           |       50 |            0.06 |            0.1   |        0     |              0     |              0     |               0     |         0.048 |             3.988 |         2.463 |           0.92  |
| ('central_complex_500', 'core_dissolved')         |       50 |            0.06 |            0.1   |      714     |              2.492 |              0.405 |               0.06  |         0.047 |             3.706 |         2.373 |           0.92  |
| ('central_complex_500', 'sham_rewired_x5')        |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0.106 |             5.375 |         2.221 |           0.92  |
| ('central_complex_500', 'core_dissolved_x5')      |       50 |            0.06 |            0.1   |      709     |              2.475 |              0.393 |               0.06  |         0.105 |             3.314 |         2.312 |           0.92  |
| ('central_complex_500', 'degree_preserving')      |       50 |            0.06 |            0.1   |      714     |              2.492 |              0.3   |               0.029 |         0.747 |             1.265 |         2.146 |           0.853 |
| ('central_complex_1000', 'connectome')            |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0     |             6.015 |         2.434 |           0.94  |
| ('central_complex_1000', 'sham_rewired')          |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0.081 |             6.016 |         2.275 |           0.94  |
| ('central_complex_1000', 'core_shuffled')         |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.47  |               0.142 |         0.03  |             4.088 |         2.429 |           0.94  |
| ('central_complex_1000', 'core_kept')             |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0.81  |             6.015 |         2.109 |           0.96  |
| ('central_complex_1000', 'core_removed')          |      100 |            0.06 |            0.04  |        0     |              0     |              0     |               0     |         0.078 |             4.496 |         2.437 |           0.94  |
| ('central_complex_1000', 'core_dissolved')        |      100 |            0.06 |            0.04  |     2374     |              3.707 |              0.343 |               0.067 |         0.082 |             4.13  |         2.3   |           0.94  |
| ('central_complex_1000', 'sham_rewired_x5')       |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0.273 |             6.019 |         2.149 |           0.94  |
| ('central_complex_1000', 'core_dissolved_x5')     |      100 |            0.06 |            0.04  |     2347.33  |              3.666 |              0.307 |               0.06  |         0.258 |             2.655 |         2.215 |           0.94  |
| ('central_complex_1000', 'degree_preserving')     |      100 |            0.06 |            0.04  |     2374     |              3.707 |              0.25  |               0.046 |         0.861 |             1.154 |         2.1   |           0.973 |
| ('central_complex_2000', 'connectome')            |      200 |            0.08 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0     |             7.547 |         2.373 |           0.975 |
| ('central_complex_2000', 'sham_rewired')          |      200 |            0.08 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0.133 |             7.548 |         2.166 |           0.975 |
| ('central_complex_2000', 'core_shuffled')         |      200 |            0.08 |            0.06  |    12699     |             10.586 |              0.347 |               0.17  |         0.064 |             4.905 |         2.367 |           0.98  |
| ('central_complex_2000', 'core_kept')             |      200 |            0.08 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0.833 |             7.547 |         1.999 |           0.988 |
| ('central_complex_2000', 'core_removed')          |      200 |            0.08 |            0.06  |        0     |              0     |              0     |               0     |         0.106 |             5.448 |         2.399 |           0.97  |
| ('central_complex_2000', 'core_dissolved')        |      200 |            0.08 |            0.06  |     4693.67  |              3.913 |              0.236 |               0.064 |         0.133 |             4.879 |         2.195 |           0.975 |
| ('central_complex_2000', 'sham_rewired_x5')       |      200 |            0.08 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0.316 |             7.548 |         2.092 |           0.975 |
| ('central_complex_2000', 'core_dissolved_x5')     |      200 |            0.08 |            0.06  |     4191.33  |              3.494 |              0.184 |               0.051 |         0.295 |             3.034 |         2.098 |           0.975 |
| ('central_complex_2000', 'degree_preserving')     |      200 |            0.08 |            0.06  |     4693.67  |              3.913 |              0.133 |               0.05  |         0.921 |             1.22  |         1.998 |           0.987 |
| ('central_complex_dio_500', 'connectome')         |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0     |             5.378 |         2.76  |           0.7   |
| ('central_complex_dio_500', 'sham_rewired')       |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0.046 |             5.377 |         2.647 |           0.7   |
| ('central_complex_dio_500', 'core_shuffled')      |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.597 |               0.119 |         0.014 |             4.402 |         2.757 |           0.7   |
| ('central_complex_dio_500', 'core_kept')          |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0.72  |             5.397 |         2.319 |           0.74  |
| ('central_complex_dio_500', 'core_removed')       |       50 |            0.06 |            0.1   |        0     |              0     |              0     |               0     |         0.048 |             3.988 |         2.768 |           0.7   |
| ('central_complex_dio_500', 'core_dissolved')     |       50 |            0.06 |            0.1   |      714     |              2.492 |              0.407 |               0.06  |         0.047 |             3.709 |         2.648 |           0.7   |
| ('central_complex_dio_500', 'sham_rewired_x5')    |       50 |            0.06 |            0.1   |     1381     |              4.82  |              0.789 |               0.119 |         0.117 |             5.375 |         2.503 |           0.7   |
| ('central_complex_dio_500', 'core_dissolved_x5')  |       50 |            0.06 |            0.1   |      710.333 |              2.479 |              0.395 |               0.06  |         0.115 |             3.037 |         2.571 |           0.7   |
| ('central_complex_dio_500', 'degree_preserving')  |       50 |            0.06 |            0.1   |      714     |              2.492 |              0.3   |               0.029 |         0.747 |             1.265 |         2.308 |           0.78  |
| ('central_complex_dio_1000', 'connectome')        |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0     |             6.015 |         2.53  |           0.96  |
| ('central_complex_dio_1000', 'sham_rewired')      |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0.081 |             6.016 |         2.342 |           0.96  |
| ('central_complex_dio_1000', 'core_shuffled')     |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.47  |               0.142 |         0.03  |             4.088 |         2.526 |           0.96  |
| ('central_complex_dio_1000', 'core_kept')         |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0.81  |             6.015 |         2.11  |           0.93  |
| ('central_complex_dio_1000', 'core_removed')      |      100 |            0.06 |            0.04  |        0     |              0     |              0     |               0     |         0.078 |             4.496 |         2.532 |           0.96  |
| ('central_complex_dio_1000', 'core_dissolved')    |      100 |            0.06 |            0.04  |     2374     |              3.707 |              0.342 |               0.067 |         0.082 |             4.132 |         2.365 |           0.96  |
| ('central_complex_dio_1000', 'sham_rewired_x5')   |      100 |            0.06 |            0.04  |     4990     |              7.793 |              0.714 |               0.142 |         0.268 |             6.018 |         2.198 |           0.96  |
| ('central_complex_dio_1000', 'core_dissolved_x5') |      100 |            0.06 |            0.04  |     2337     |              3.65  |              0.303 |               0.06  |         0.254 |             2.744 |         2.257 |           0.96  |
| ('central_complex_dio_1000', 'degree_preserving') |      100 |            0.06 |            0.04  |     2374     |              3.707 |              0.25  |               0.046 |         0.861 |             1.154 |         2.099 |           0.947 |
| ('central_complex_dio_2000', 'connectome')        |      200 |            0.05 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0     |             7.547 |         2.411 |           0.945 |
| ('central_complex_dio_2000', 'sham_rewired')      |      200 |            0.05 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0.133 |             7.547 |         2.182 |           0.945 |
| ('central_complex_dio_2000', 'core_shuffled')     |      200 |            0.05 |            0.06  |    12699     |             10.586 |              0.347 |               0.17  |         0.064 |             4.905 |         2.407 |           0.955 |
| ('central_complex_dio_2000', 'core_kept')         |      200 |            0.05 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0.833 |             7.547 |         2.016 |           0.983 |
| ('central_complex_dio_2000', 'core_removed')      |      200 |            0.05 |            0.06  |        0     |              0     |              0     |               0     |         0.106 |             5.448 |         2.435 |           0.945 |
| ('central_complex_dio_2000', 'core_dissolved')    |      200 |            0.05 |            0.06  |     4693.67  |              3.913 |              0.231 |               0.063 |         0.133 |             4.875 |         2.213 |           0.945 |
| ('central_complex_dio_2000', 'sham_rewired_x5')   |      200 |            0.05 |            0.06  |    12699     |             10.586 |              0.63  |               0.17  |         0.317 |             7.548 |         2.094 |           0.945 |
| ('central_complex_dio_2000', 'core_dissolved_x5') |      200 |            0.05 |            0.06  |     4274     |              3.563 |              0.187 |               0.052 |         0.295 |             2.923 |         2.109 |           0.945 |
| ('central_complex_dio_2000', 'degree_preserving') |      200 |            0.05 |            0.06  |     4693.67  |              3.913 |              0.133 |               0.05  |         0.921 |             1.22  |         2.013 |           0.985 |
| ('mushroom_body_500', 'connectome')               |       50 |            0.68 |            0.64  |      334     |              2.476 |              0.491 |               0.373 |         0     |             3.298 |         2.209 |           1     |
| ('mushroom_body_500', 'core_shuffled')            |       50 |            0.68 |            0.64  |      334     |              2.476 |              0.176 |               0.373 |         0.018 |             2.567 |         2.09  |           1     |
| ('mushroom_body_500', 'core_kept')                |       50 |            0.68 |            0.64  |      334     |              2.476 |              0.491 |               0.373 |         0.824 |             3.317 |         2.099 |           0.987 |
| ('mushroom_body_500', 'core_removed')             |       50 |            0.68 |            0.64  |        0     |              0     |              0     |               0     |         0.025 |             3.131 |         2.498 |           0.88  |
| ('mushroom_body_500', 'degree_preserving')        |       50 |            0.68 |            0.64  |      154.667 |              1.146 |              0.113 |               0.106 |         0.845 |             1.827 |         2.113 |           0.94  |
| ('mushroom_body_1000', 'connectome')              |      100 |            0.8  |            0.82  |      950     |              3.18  |              0.451 |               0.498 |         0     |             4.151 |         2.414 |           1     |
| ('mushroom_body_1000', 'core_shuffled')           |      100 |            0.8  |            0.82  |      950     |              3.18  |              0.151 |               0.498 |         0.025 |             3.173 |         2.239 |           1     |
| ('mushroom_body_1000', 'core_kept')               |      100 |            0.8  |            0.82  |      950     |              3.18  |              0.451 |               0.498 |         0.842 |             4.16  |         2.306 |           0.98  |
| ('mushroom_body_1000', 'core_removed')            |      100 |            0.8  |            0.82  |        0     |              0     |              0     |               0     |         0.032 |             4.252 |         3.233 |           0.79  |
| ('mushroom_body_1000', 'degree_preserving')       |      100 |            0.8  |            0.82  |      623.667 |              2.087 |              0.141 |               0.173 |         0.872 |             2.749 |         2.292 |           0.907 |
| ('mushroom_body_2000', 'connectome')              |      200 |            0.51 |            0.545 |     2279     |              4.502 |              0.351 |               0.462 |         0     |             5.121 |         2.498 |           0.96  |
| ('mushroom_body_2000', 'core_shuffled')           |      200 |            0.51 |            0.545 |     2279     |              4.502 |              0.147 |               0.462 |         0.035 |             4.592 |         2.359 |           0.958 |
| ('mushroom_body_2000', 'core_kept')               |      200 |            0.51 |            0.545 |     2279     |              4.502 |              0.351 |               0.462 |         0.834 |             5.116 |         2.449 |           0.907 |
| ('mushroom_body_2000', 'core_removed')            |      200 |            0.51 |            0.545 |        0     |              0     |              0     |               0     |         0.045 |             5.443 |         3.068 |           0.75  |
| ('mushroom_body_2000', 'degree_preserving')       |      200 |            0.51 |            0.545 |     1788.67  |              3.534 |              0.117 |               0.145 |         0.873 |             3.83  |         2.419 |           0.867 |

