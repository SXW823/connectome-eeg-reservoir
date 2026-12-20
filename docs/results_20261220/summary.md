## Clean test accuracy (mean over 9 subjects x 5 seeds)

| name              |   central_complex_1000 |   mushroom_body_1000 |   sensorimotor_1000 |
|:------------------|-----------------------:|---------------------:|--------------------:|
| connectome        |                  0.519 |                0.547 |               0.545 |
| degree_preserving |                  0.604 |                0.542 |               0.612 |
| shuffled_weights  |                  0.546 |                0.548 |               0.573 |
| erdos_renyi       |                  0.617 |                0.53  |               0.616 |
| no_recurrence     |                  0.503 |                0.506 |               0.25  |
| csp_lda           |                  0.611 |                0.611 |               0.611 |
| eegnet            |                  0.611 |                0.611 |               0.611 |

## Hyperparameter spread (std of inner-CV acc over grid) and wiring cost (sum |W| x rho)

|                                               |   grid_cv_std |   grid_cv_best |   wiring_cost |   rho |   reach_success |
|:----------------------------------------------|--------------:|---------------:|--------------:|------:|----------------:|
| ('central_complex_1000', 'connectome')        |         0.045 |          0.549 |      1064.02  | 1.226 |           0.394 |
| ('central_complex_1000', 'degree_preserving') |         0.079 |          0.669 |      6314.6   | 1.393 |           0.508 |
| ('central_complex_1000', 'erdos_renyi')       |         0.082 |          0.679 |      6855.58  | 1.357 |           0.519 |
| ('central_complex_1000', 'no_recurrence')     |         0.035 |          0.512 |         0     | 0.5   |           0.347 |
| ('central_complex_1000', 'shuffled_weights')  |         0.053 |          0.589 |      2396.28  | 1.478 |           0.436 |
| ('mushroom_body_1000', 'connectome')          |         0.052 |          0.586 |       999.917 | 1.321 |           0.442 |
| ('mushroom_body_1000', 'degree_preserving')   |         0.055 |          0.594 |      1538     | 1.271 |           0.429 |
| ('mushroom_body_1000', 'erdos_renyi')         |         0.044 |          0.564 |      1499.28  | 1.398 |           0.403 |
| ('mushroom_body_1000', 'no_recurrence')       |         0.035 |          0.513 |         0     | 0.5   |           0.344 |
| ('mushroom_body_1000', 'shuffled_weights')    |         0.05  |          0.593 |      1147.49  | 1.401 |           0.433 |
| ('sensorimotor_1000', 'connectome')           |         0.077 |          0.603 |      1184.26  | 1.4   |           0.437 |
| ('sensorimotor_1000', 'degree_preserving')    |         0.087 |          0.685 |      3150.56  | 1.289 |           0.52  |
| ('sensorimotor_1000', 'erdos_renyi')          |         0.088 |          0.694 |      3548.73  | 1.27  |           0.522 |
| ('sensorimotor_1000', 'no_recurrence')        |         0     |          0.25  |         0     | 0.5   |           0     |
| ('sensorimotor_1000', 'shuffled_weights')     |         0.083 |          0.651 |      1932.43  | 1.256 |           0.481 |

## Chosen spectral radius (count of runs)

|                                               |   0.5 |   0.8 |   0.95 |   1.1 |   1.3 |   1.6 |
|:----------------------------------------------|------:|------:|-------:|------:|------:|------:|
| ('central_complex_1000', 'connectome')        |    10 |     3 |      1 |     2 |     6 |    23 |
| ('central_complex_1000', 'degree_preserving') |     1 |     2 |      2 |     4 |    11 |    25 |
| ('central_complex_1000', 'erdos_renyi')       |     1 |     1 |      1 |     6 |    18 |    18 |
| ('central_complex_1000', 'no_recurrence')     |    45 |     0 |      0 |     0 |     0 |     0 |
| ('central_complex_1000', 'shuffled_weights')  |     1 |     1 |      2 |     1 |     6 |    34 |
| ('mushroom_body_1000', 'connectome')          |     2 |     4 |      3 |     5 |     9 |    22 |
| ('mushroom_body_1000', 'degree_preserving')   |     1 |     2 |      4 |    10 |    15 |    13 |
| ('mushroom_body_1000', 'erdos_renyi')         |     3 |     1 |      0 |     4 |    10 |    27 |
| ('mushroom_body_1000', 'no_recurrence')       |    45 |     0 |      0 |     0 |     0 |     0 |
| ('mushroom_body_1000', 'shuffled_weights')    |     2 |     0 |      3 |     3 |    11 |    26 |
| ('sensorimotor_1000', 'connectome')           |     0 |     1 |      4 |     4 |    12 |    24 |
| ('sensorimotor_1000', 'degree_preserving')    |     0 |     3 |      4 |     9 |    15 |    14 |
| ('sensorimotor_1000', 'erdos_renyi')          |     1 |     2 |      5 |     7 |    18 |    12 |
| ('sensorimotor_1000', 'no_recurrence')        |    45 |     0 |      0 |     0 |     0 |     0 |
| ('sensorimotor_1000', 'shuffled_weights')     |     0 |     4 |      2 |    13 |    15 |    11 |

## Connectome minus null, paired over 9 subjects (Wilcoxon, Holm within subnet x measure)

| subnet               | measure               | null              |   mean_diff |   wins |      p |   p_holm |
|:---------------------|:----------------------|:------------------|------------:|-------:|-------:|---------:|
| sensorimotor_1000    | clean_acc             | degree_preserving |     -0.0671 |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | clean_acc             | shuffled_weights  |     -0.0282 |      2 | 0.0391 |   0.0391 |
| sensorimotor_1000    | clean_acc             | erdos_renyi       |     -0.0704 |      0 | 0.0039 |   0.0117 |
| mushroom_body_1000   | clean_acc             | degree_preserving |      0.0051 |      7 | 0.3008 |   0.6016 |
| mushroom_body_1000   | clean_acc             | shuffled_weights  |     -0.0008 |      5 | 0.8477 |   0.8477 |
| mushroom_body_1000   | clean_acc             | erdos_renyi       |      0.017  |      7 | 0.0195 |   0.0586 |
| central_complex_1000 | clean_acc             | degree_preserving |     -0.0846 |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | clean_acc             | shuffled_weights  |     -0.0269 |      1 | 0.0078 |   0.0117 |
| central_complex_1000 | clean_acc             | erdos_renyi       |     -0.0979 |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | retained_at_0dB       | degree_preserving |      0.0677 |      9 | 0.0039 |   0.0117 |
| sensorimotor_1000    | retained_at_0dB       | shuffled_weights  |      0.0405 |      9 | 0.0039 |   0.0117 |
| sensorimotor_1000    | retained_at_0dB       | erdos_renyi       |      0.0648 |      9 | 0.0039 |   0.0117 |
| mushroom_body_1000   | retained_at_0dB       | degree_preserving |     -0.0274 |      2 | 0.0273 |   0.0586 |
| mushroom_body_1000   | retained_at_0dB       | shuffled_weights  |     -0.0132 |      3 | 0.0977 |   0.0977 |
| mushroom_body_1000   | retained_at_0dB       | erdos_renyi       |     -0.0298 |      2 | 0.0195 |   0.0586 |
| central_complex_1000 | retained_at_0dB       | degree_preserving |      0.0933 |      9 | 0.0039 |   0.0117 |
| central_complex_1000 | retained_at_0dB       | shuffled_weights  |      0.0273 |      8 | 0.0117 |   0.0117 |
| central_complex_1000 | retained_at_0dB       | erdos_renyi       |      0.1021 |      9 | 0.0039 |   0.0117 |
| sensorimotor_1000    | pruning_auc_frozen    | degree_preserving |     -0.1289 |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | pruning_auc_frozen    | shuffled_weights  |     -0.0314 |      2 | 0.0273 |   0.0273 |
| sensorimotor_1000    | pruning_auc_frozen    | erdos_renyi       |     -0.1489 |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | pruning_auc_retrained | degree_preserving |     -0.0932 |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | pruning_auc_retrained | shuffled_weights  |     -0.0302 |      1 | 0.0078 |   0.0117 |
| sensorimotor_1000    | pruning_auc_retrained | erdos_renyi       |     -0.1029 |      0 | 0.0039 |   0.0117 |
| mushroom_body_1000   | pruning_auc_frozen    | degree_preserving |      0.0151 |      9 | 0.0039 |   0.0117 |
| mushroom_body_1000   | pruning_auc_frozen    | shuffled_weights  |      0.0232 |      8 | 0.0078 |   0.0117 |
| mushroom_body_1000   | pruning_auc_frozen    | erdos_renyi       |      0.0237 |      9 | 0.0039 |   0.0117 |
| mushroom_body_1000   | pruning_auc_retrained | degree_preserving |     -0.001  |      5 | 1      |   1      |
| mushroom_body_1000   | pruning_auc_retrained | shuffled_weights  |      0.0123 |      8 | 0.0195 |   0.0391 |
| mushroom_body_1000   | pruning_auc_retrained | erdos_renyi       |      0.0164 |      8 | 0.0078 |   0.0234 |
| central_complex_1000 | pruning_auc_frozen    | degree_preserving |     -0.0505 |      1 | 0.0273 |   0.0547 |
| central_complex_1000 | pruning_auc_frozen    | shuffled_weights  |     -0.0399 |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | pruning_auc_frozen    | erdos_renyi       |     -0.0633 |      2 | 0.0273 |   0.0547 |
| central_complex_1000 | pruning_auc_retrained | degree_preserving |     -0.0717 |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | pruning_auc_retrained | shuffled_weights  |     -0.0228 |      1 | 0.0078 |   0.0156 |
| central_complex_1000 | pruning_auc_retrained | erdos_renyi       |     -0.0771 |      1 | 0.0078 |   0.0156 |
| sensorimotor_1000    | grid_cv_std           | degree_preserving |     -0.0091 |      1 | 0.0078 |   0.0234 |
| sensorimotor_1000    | grid_cv_std           | shuffled_weights  |     -0.0059 |      3 | 0.0977 |   0.0977 |
| sensorimotor_1000    | grid_cv_std           | erdos_renyi       |     -0.0102 |      1 | 0.0078 |   0.0234 |
| sensorimotor_1000    | wiring_cost           | degree_preserving |  -1966.3    |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | wiring_cost           | shuffled_weights  |   -748.175  |      0 | 0.0039 |   0.0117 |
| sensorimotor_1000    | wiring_cost           | erdos_renyi       |  -2364.47   |      0 | 0.0039 |   0.0117 |
| mushroom_body_1000   | grid_cv_std           | degree_preserving |     -0.0022 |      3 | 0.0742 |   0.1484 |
| mushroom_body_1000   | grid_cv_std           | shuffled_weights  |      0.0022 |      6 | 0.2031 |   0.2031 |
| mushroom_body_1000   | grid_cv_std           | erdos_renyi       |      0.0086 |      9 | 0.0039 |   0.0117 |
| mushroom_body_1000   | wiring_cost           | degree_preserving |   -538.085  |      0 | 0.0039 |   0.0117 |
| mushroom_body_1000   | wiring_cost           | shuffled_weights  |   -147.571  |      0 | 0.0039 |   0.0117 |
| mushroom_body_1000   | wiring_cost           | erdos_renyi       |   -499.36   |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | grid_cv_std           | degree_preserving |     -0.0349 |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | grid_cv_std           | shuffled_weights  |     -0.0084 |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | grid_cv_std           | erdos_renyi       |     -0.0377 |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | wiring_cost           | degree_preserving |  -5250.57   |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | wiring_cost           | shuffled_weights  |  -1332.25   |      0 | 0.0039 |   0.0117 |
| central_complex_1000 | wiring_cost           | erdos_renyi       |  -5791.55   |      0 | 0.0039 |   0.0117 |
