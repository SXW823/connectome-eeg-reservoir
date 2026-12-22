# Experiment 6

Few-shot: 2 subjects, trials per class [np.int64(5), np.int64(10), np.int64(20), np.int64(40), np.int64(72)], 20 resamples per size (1 at the full size).

## Mean test accuracy (session 1), by trials per class

|                                                              |     5 |    10 |    20 |    40 |    72 |
|:-------------------------------------------------------------|------:|------:|------:|------:|------:|
| ('mushroom_body_1000', 'csp', 'connectome')                  | 0.527 | 0.594 | 0.634 | 0.676 | 0.705 |
| ('mushroom_body_1000', 'csp', 'csp_lda')                     | 0.535 | 0.642 | 0.697 | 0.707 | 0.729 |
| ('mushroom_body_1000', 'csp', 'degree_preserving')           | 0.52  | 0.581 | 0.627 | 0.668 | 0.705 |
| ('mushroom_body_1000', 'csp', 'erdos_renyi')                 | 0.479 | 0.57  | 0.623 | 0.672 | 0.699 |
| ('mushroom_body_1000', 'csp', 'no_recurrence')               | 0.499 | 0.557 | 0.607 | 0.637 | 0.656 |
| ('mushroom_body_1000', 'csp', 'reciprocity_preserving')      | 0.519 | 0.579 | 0.633 | 0.67  | 0.697 |
| ('mushroom_body_1000', 'csp', 'shuffled_weights')            | 0.51  | 0.576 | 0.624 | 0.67  | 0.697 |
| ('mushroom_body_1000', 'envelope', 'connectome')             | 0.355 | 0.375 | 0.422 | 0.461 | 0.481 |
| ('mushroom_body_1000', 'envelope', 'csp_lda')                | 0.535 | 0.642 | 0.697 | 0.707 | 0.729 |
| ('mushroom_body_1000', 'envelope', 'degree_preserving')      | 0.371 | 0.39  | 0.421 | 0.463 | 0.488 |
| ('mushroom_body_1000', 'envelope', 'erdos_renyi')            | 0.27  | 0.294 | 0.345 | 0.381 | 0.432 |
| ('mushroom_body_1000', 'envelope', 'no_recurrence')          | 0.351 | 0.365 | 0.396 | 0.435 | 0.445 |
| ('mushroom_body_1000', 'envelope', 'reciprocity_preserving') | 0.36  | 0.385 | 0.423 | 0.451 | 0.473 |
| ('mushroom_body_1000', 'envelope', 'shuffled_weights')       | 0.34  | 0.37  | 0.408 | 0.452 | 0.483 |
| ('sensorimotor_1000', 'csp', 'connectome')                   | 0.493 | 0.545 | 0.613 | 0.679 | 0.717 |
| ('sensorimotor_1000', 'csp', 'csp_lda')                      | 0.535 | 0.642 | 0.697 | 0.707 | 0.729 |
| ('sensorimotor_1000', 'csp', 'degree_preserving')            | 0.589 | 0.65  | 0.706 | 0.73  | 0.758 |
| ('sensorimotor_1000', 'csp', 'erdos_renyi')                  | 0.601 | 0.664 | 0.717 | 0.743 | 0.766 |
| ('sensorimotor_1000', 'csp', 'no_recurrence')                | 0.25  | 0.25  | 0.25  | 0.25  | 0.25  |
| ('sensorimotor_1000', 'csp', 'reciprocity_preserving')       | 0.594 | 0.651 | 0.699 | 0.728 | 0.761 |
| ('sensorimotor_1000', 'csp', 'shuffled_weights')             | 0.549 | 0.597 | 0.656 | 0.689 | 0.729 |
| ('sensorimotor_1000', 'envelope', 'connectome')              | 0.377 | 0.402 | 0.422 | 0.442 | 0.485 |
| ('sensorimotor_1000', 'envelope', 'csp_lda')                 | 0.535 | 0.642 | 0.697 | 0.707 | 0.729 |
| ('sensorimotor_1000', 'envelope', 'degree_preserving')       | 0.415 | 0.445 | 0.486 | 0.505 | 0.54  |
| ('sensorimotor_1000', 'envelope', 'erdos_renyi')             | 0.415 | 0.444 | 0.49  | 0.507 | 0.532 |
| ('sensorimotor_1000', 'envelope', 'no_recurrence')           | 0.25  | 0.25  | 0.25  | 0.25  | 0.25  |
| ('sensorimotor_1000', 'envelope', 'reciprocity_preserving')  | 0.386 | 0.43  | 0.474 | 0.501 | 0.534 |
| ('sensorimotor_1000', 'envelope', 'shuffled_weights')        | 0.38  | 0.411 | 0.446 | 0.468 | 0.493 |

## Leave-one-subject-out: mean accuracy by target calibration trials per class

|                                                 |     0 |     5 |
|:------------------------------------------------|------:|------:|
| ('sensorimotor_1000', 'connectome')             | 0.646 | 0.632 |
| ('sensorimotor_1000', 'csp_lda')                | 0.615 | 0.615 |
| ('sensorimotor_1000', 'degree_preserving')      | 0.597 | 0.618 |
| ('sensorimotor_1000', 'erdos_renyi')            | 0.594 | 0.59  |
| ('sensorimotor_1000', 'no_recurrence')          | 0.25  | 0.25  |
| ('sensorimotor_1000', 'reciprocity_preserving') | 0.583 | 0.583 |
| ('sensorimotor_1000', 'shuffled_weights')       | 0.604 | 0.608 |

## Pre-registered comparisons (area under the learning curve, Holm over the two primary nulls)

| subnet             | input    | measure   | n_per_class   | comparison                          |   mean_diff |   ci_lo |   ci_hi |   wins |   n |   p |   p_holm |
|:-------------------|:---------|:----------|:--------------|:------------------------------------|------------:|--------:|--------:|-------:|----:|----:|---------:|
| mushroom_body_1000 | csp      | aulc      | all           | connectome - degree_preserving      |      0.0068 |  0.0023 |  0.0114 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | aulc      | all           | connectome - reciprocity_preserving |      0.0075 |  0.0016 |  0.0133 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | aulc      | all           | connectome - shuffled_weights       |      0.0118 |  0.0083 |  0.0154 |      2 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | aulc      | all           | connectome - erdos_renyi            |      0.0183 |  0.0182 |  0.0184 |      2 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | aulc      | all           | connectome - degree_preserving      |     -0.0078 | -0.0159 |  0.0003 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | aulc      | all           | connectome - reciprocity_preserving |      0.0004 | -0.0017 |  0.0026 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | aulc      | all           | connectome - shuffled_weights       |      0.0084 |  0.006  |  0.0107 |      2 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | aulc      | all           | connectome - erdos_renyi            |      0.0742 |  0.0633 |  0.085  |      2 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | aulc      | all           | connectome - degree_preserving      |     -0.0772 | -0.0782 | -0.0761 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | aulc      | all           | connectome - reciprocity_preserving |     -0.0774 | -0.0784 | -0.0764 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | aulc      | all           | connectome - shuffled_weights       |     -0.0346 | -0.0416 | -0.0276 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | aulc      | all           | connectome - erdos_renyi            |     -0.0886 | -0.0897 | -0.0876 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | aulc      | all           | connectome - degree_preserving      |     -0.0526 | -0.0542 | -0.051  |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | aulc      | all           | connectome - reciprocity_preserving |     -0.0394 | -0.0491 | -0.0297 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | aulc      | all           | connectome - shuffled_weights       |     -0.0142 | -0.018  | -0.0105 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | aulc      | all           | connectome - erdos_renyi            |     -0.0519 | -0.061  | -0.0429 |      0 |   2 | 0.5 |      nan |

## Connectome minus primary nulls at each training size

| subnet             | input    | measure   |   n_per_class | comparison                          |   mean_diff |   ci_lo |   ci_hi |   wins |   n |   p |   p_holm |
|:-------------------|:---------|:----------|--------------:|:------------------------------------|------------:|--------:|--------:|-------:|----:|----:|---------:|
| mushroom_body_1000 | csp      | acc       |             5 | connectome - degree_preserving      |      0.0076 |  0.0076 |  0.0076 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | acc       |             5 | connectome - reciprocity_preserving |      0.0087 | -0.0023 |  0.0196 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | csp      | acc       |            10 | connectome - degree_preserving      |      0.0125 |  0.0076 |  0.0174 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | acc       |            10 | connectome - reciprocity_preserving |      0.0143 |  0.0007 |  0.028  |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | acc       |            20 | connectome - degree_preserving      |      0.0063 |  0.0003 |  0.0123 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | acc       |            20 | connectome - reciprocity_preserving |      0.0003 | -0.0009 |  0.0016 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | csp      | acc       |            40 | connectome - degree_preserving      |      0.0073 | -0.0002 |  0.0148 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | csp      | acc       |            40 | connectome - reciprocity_preserving |      0.0056 |  0.0007 |  0.0106 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | csp      | acc       |            72 | connectome - degree_preserving      |      0.0003 | -0.0042 |  0.0049 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | csp      | acc       |            72 | connectome - reciprocity_preserving |      0.0083 |  0.0069 |  0.0097 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | envelope | acc       |             5 | connectome - degree_preserving      |     -0.0159 | -0.0229 | -0.0089 |      0 |   2 | 0.5 |        1 |
| mushroom_body_1000 | envelope | acc       |             5 | connectome - reciprocity_preserving |     -0.0045 | -0.0167 |  0.0076 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | acc       |            10 | connectome - degree_preserving      |     -0.0154 | -0.0241 | -0.0066 |      0 |   2 | 0.5 |        1 |
| mushroom_body_1000 | envelope | acc       |            10 | connectome - reciprocity_preserving |     -0.0104 | -0.0146 | -0.0062 |      0 |   2 | 0.5 |        1 |
| mushroom_body_1000 | envelope | acc       |            20 | connectome - degree_preserving      |      0.0007 | -0.0087 |  0.0101 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | acc       |            20 | connectome - reciprocity_preserving |     -0.001  | -0.0024 |  0.0005 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | acc       |            40 | connectome - degree_preserving      |     -0.0021 | -0.0049 |  0.0007 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | acc       |            40 | connectome - reciprocity_preserving |      0.01   |  0.0061 |  0.0139 |      2 |   2 | 0.5 |        1 |
| mushroom_body_1000 | envelope | acc       |            72 | connectome - degree_preserving      |     -0.0063 | -0.0187 |  0.0062 |      1 |   2 | 1   |        1 |
| mushroom_body_1000 | envelope | acc       |            72 | connectome - reciprocity_preserving |      0.008  |  0.0049 |  0.0111 |      2 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |             5 | connectome - degree_preserving      |     -0.0963 | -0.1108 | -0.0818 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |             5 | connectome - reciprocity_preserving |     -0.1012 | -0.1073 | -0.0951 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            10 | connectome - degree_preserving      |     -0.1052 | -0.1219 | -0.0885 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            10 | connectome - reciprocity_preserving |     -0.1062 | -0.1062 | -0.1061 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            20 | connectome - degree_preserving      |     -0.0927 | -0.0979 | -0.0875 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            20 | connectome - reciprocity_preserving |     -0.086  | -0.0873 | -0.0847 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            40 | connectome - degree_preserving      |     -0.051  | -0.0526 | -0.0495 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            40 | connectome - reciprocity_preserving |     -0.0493 | -0.0514 | -0.0472 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            72 | connectome - degree_preserving      |     -0.0406 | -0.0444 | -0.0368 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | csp      | acc       |            72 | connectome - reciprocity_preserving |     -0.0441 | -0.0444 | -0.0438 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |             5 | connectome - degree_preserving      |     -0.0385 | -0.0498 | -0.0271 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |             5 | connectome - reciprocity_preserving |     -0.0097 | -0.0155 | -0.004  |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            10 | connectome - degree_preserving      |     -0.0435 | -0.0498 | -0.0372 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            10 | connectome - reciprocity_preserving |     -0.0279 | -0.0286 | -0.0271 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            20 | connectome - degree_preserving      |     -0.0633 | -0.0707 | -0.0559 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            20 | connectome - reciprocity_preserving |     -0.0519 | -0.0639 | -0.0399 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            40 | connectome - degree_preserving      |     -0.0635 | -0.0668 | -0.0601 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            40 | connectome - reciprocity_preserving |     -0.0591 | -0.0701 | -0.0481 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            72 | connectome - degree_preserving      |     -0.0545 | -0.0694 | -0.0396 |      0 |   2 | 0.5 |        1 |
| sensorimotor_1000  | envelope | acc       |            72 | connectome - reciprocity_preserving |     -0.0483 | -0.0687 | -0.0278 |      0 |   2 | 0.5 |        1 |

## Reservoir minus CSP+LDA (F3, descriptive)

| subnet             | input    | measure   |   n_per_class | comparison                  |   mean_diff |   ci_lo |   ci_hi |   wins |   n |   p |   p_holm |
|:-------------------|:---------|:----------|--------------:|:----------------------------|------------:|--------:|--------:|-------:|----:|----:|---------:|
| mushroom_body_1000 | csp      | acc       |             5 | connectome - csp_lda        |     -0.0077 | -0.0224 |  0.0069 |      1 |   2 | 1   |      nan |
| mushroom_body_1000 | csp      | acc       |             5 | degree_preserving - csp_lda |     -0.0154 | -0.03   | -0.0007 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            10 | connectome - csp_lda        |     -0.0482 | -0.0627 | -0.0337 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            10 | degree_preserving - csp_lda |     -0.0607 | -0.0703 | -0.051  |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            20 | connectome - csp_lda        |     -0.0635 | -0.0675 | -0.0595 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            20 | degree_preserving - csp_lda |     -0.0699 | -0.0719 | -0.0679 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            40 | connectome - csp_lda        |     -0.0309 | -0.0316 | -0.0302 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            40 | degree_preserving - csp_lda |     -0.0382 | -0.045  | -0.0314 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            72 | connectome - csp_lda        |     -0.0243 | -0.0285 | -0.0201 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | csp      | acc       |            72 | degree_preserving - csp_lda |     -0.0247 | -0.025  | -0.0243 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |             5 | connectome - csp_lda        |     -0.1799 | -0.1872 | -0.1727 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |             5 | degree_preserving - csp_lda |     -0.1641 | -0.1642 | -0.1639 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            10 | connectome - csp_lda        |     -0.2671 | -0.271  | -0.2632 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            10 | degree_preserving - csp_lda |     -0.2517 | -0.2644 | -0.2391 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            20 | connectome - csp_lda        |     -0.2754 | -0.2823 | -0.2686 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            20 | degree_preserving - csp_lda |     -0.2761 | -0.2786 | -0.2736 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            40 | connectome - csp_lda        |     -0.2453 | -0.2483 | -0.2424 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            40 | degree_preserving - csp_lda |     -0.2432 | -0.2434 | -0.2431 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            72 | connectome - csp_lda        |     -0.2479 | -0.2576 | -0.2382 |      0 |   2 | 0.5 |      nan |
| mushroom_body_1000 | envelope | acc       |            72 | degree_preserving - csp_lda |     -0.2417 | -0.2444 | -0.2389 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |             5 | connectome - csp_lda        |     -0.0425 | -0.0465 | -0.0385 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |             5 | degree_preserving - csp_lda |      0.0537 |  0.0432 |  0.0642 |      2 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            10 | connectome - csp_lda        |     -0.097  | -0.0983 | -0.0958 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            10 | degree_preserving - csp_lda |      0.0082 | -0.0097 |  0.026  |      1 |   2 | 1   |      nan |
| sensorimotor_1000  | csp      | acc       |            20 | connectome - csp_lda        |     -0.084  | -0.0925 | -0.0755 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            20 | degree_preserving - csp_lda |      0.0087 |  0.0054 |  0.012  |      2 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            40 | connectome - csp_lda        |     -0.0276 | -0.0306 | -0.0247 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            40 | degree_preserving - csp_lda |      0.0234 |  0.022  |  0.0248 |      2 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            72 | connectome - csp_lda        |     -0.0118 | -0.0229 | -0.0007 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | csp      | acc       |            72 | degree_preserving - csp_lda |      0.0288 |  0.0215 |  0.0361 |      2 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |             5 | connectome - csp_lda        |     -0.1584 | -0.1806 | -0.1363 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |             5 | degree_preserving - csp_lda |     -0.12   | -0.1307 | -0.1092 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            10 | connectome - csp_lda        |     -0.2401 | -0.2568 | -0.2234 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            10 | degree_preserving - csp_lda |     -0.1966 | -0.2069 | -0.1863 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            20 | connectome - csp_lda        |     -0.2749 | -0.2873 | -0.2625 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            20 | degree_preserving - csp_lda |     -0.2116 | -0.2314 | -0.1918 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            40 | connectome - csp_lda        |     -0.265  | -0.2684 | -0.2616 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            40 | degree_preserving - csp_lda |     -0.2016 | -0.2083 | -0.1948 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            72 | connectome - csp_lda        |     -0.2438 | -0.2458 | -0.2417 |      0 |   2 | 0.5 |      nan |
| sensorimotor_1000  | envelope | acc       |            72 | degree_preserving - csp_lda |     -0.1892 | -0.2021 | -0.1764 |      0 |   2 | 0.5 |      nan |

## Leave-one-subject-out, connectome minus primary nulls

| subnet            | input   | measure   |   n_per_class | comparison                          |   mean_diff |   ci_lo |   ci_hi |   wins |   n |   p |   p_holm |
|:------------------|:--------|:----------|--------------:|:------------------------------------|------------:|--------:|--------:|-------:|----:|----:|---------:|
| sensorimotor_1000 | csp     | loso_acc  |             0 | connectome - degree_preserving      |      0.0486 |  0.0486 |  0.0486 |      1 |   1 |   1 |        1 |
| sensorimotor_1000 | csp     | loso_acc  |             0 | connectome - reciprocity_preserving |      0.0625 |  0.0625 |  0.0625 |      1 |   1 |   1 |        1 |
| sensorimotor_1000 | csp     | loso_acc  |             5 | connectome - degree_preserving      |      0.0139 |  0.0139 |  0.0139 |      1 |   1 |   1 |        1 |
| sensorimotor_1000 | csp     | loso_acc  |             5 | connectome - reciprocity_preserving |      0.0486 |  0.0486 |  0.0486 |      1 |   1 |   1 |        1 |
