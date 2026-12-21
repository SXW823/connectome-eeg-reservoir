# Experiment 4

9 subjects, 5 seeds, rho grid max 3.2.

## Clean test accuracy (mean over subjects x seeds)

|                                      |   central_complex_1000 |   central_complex_2000 |   central_complex_500 |   mushroom_body_1000 |   mushroom_body_2000 |   mushroom_body_500 |   sensorimotor_1000 |   sensorimotor_2000 |   sensorimotor_500 |
|:-------------------------------------|-----------------------:|-----------------------:|----------------------:|---------------------:|---------------------:|--------------------:|--------------------:|--------------------:|-------------------:|
| ('fro', 'connectome')                |                  0.547 |                  0.563 |                 0.536 |                0.545 |                0.549 |               0.534 |               0.552 |               0.598 |              0.504 |
| ('fro', 'degree_preserving')         |                  0.608 |                  0.606 |                 0.581 |                0.555 |                0.561 |               0.544 |               0.615 |               0.627 |              0.613 |
| ('fro', 'erdos_renyi')               |                  0.614 |                  0.626 |                 0.595 |                0.576 |                0.579 |               0.559 |               0.614 |               0.622 |              0.604 |
| ('fro', 'no_recurrence')             |                  0.503 |                  0.503 |                 0.499 |                0.506 |                0.506 |               0.501 |               0.25  |               0.25  |              0.25  |
| ('fro', 'reciprocity_preserving')    |                  0.6   |                  0.608 |                 0.588 |                0.546 |                0.56  |               0.545 |               0.619 |               0.62  |              0.607 |
| ('fro', 'shuffled_weights')          |                  0.58  |                  0.603 |                 0.562 |                0.545 |                0.544 |               0.523 |               0.568 |               0.608 |              0.525 |
| ('radius', 'connectome')             |                  0.543 |                  0.557 |                 0.541 |                0.549 |                0.543 |               0.534 |               0.565 |               0.596 |              0.507 |
| ('radius', 'degree_preserving')      |                  0.604 |                  0.608 |                 0.58  |                0.542 |                0.543 |               0.542 |               0.612 |               0.626 |              0.607 |
| ('radius', 'erdos_renyi')            |                  0.615 |                  0.625 |                 0.592 |                0.536 |                0.547 |               0.53  |               0.615 |               0.624 |              0.604 |
| ('radius', 'no_recurrence')          |                  0.503 |                  0.503 |                 0.499 |                0.506 |                0.506 |               0.501 |               0.25  |               0.25  |              0.25  |
| ('radius', 'reciprocity_preserving') |                  0.597 |                  0.609 |                 0.58  |                0.543 |                0.548 |               0.544 |               0.62  |               0.623 |              0.606 |
| ('radius', 'shuffled_weights')       |                  0.579 |                  0.608 |                 0.561 |                0.55  |                0.553 |               0.523 |               0.572 |               0.602 |              0.526 |

## Connectome minus null, clean accuracy (paired over subjects, Holm within norm x subnet)

| norm   | subnet               | null                   |   mean_diff |   wins |   n |      p |   p_holm |
|:-------|:---------------------|:-----------------------|------------:|-------:|----:|-------:|---------:|
| fro    | central_complex_1000 | reciprocity_preserving |     -0.0531 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_1000 | degree_preserving      |     -0.0608 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_1000 | shuffled_weights       |     -0.0331 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_1000 | erdos_renyi            |     -0.0667 |      1 |   9 | 0.0078 |   0.0156 |
| fro    | central_complex_2000 | reciprocity_preserving |     -0.0455 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_2000 | degree_preserving      |     -0.0436 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_2000 | shuffled_weights       |     -0.0407 |      1 |   9 | 0.0078 |   0.0156 |
| fro    | central_complex_2000 | erdos_renyi            |     -0.0638 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_500  | reciprocity_preserving |     -0.052  |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_500  | degree_preserving      |     -0.0454 |      0 |   9 | 0.0078 |   0.0156 |
| fro    | central_complex_500  | shuffled_weights       |     -0.0258 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | central_complex_500  | erdos_renyi            |     -0.0591 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | mushroom_body_1000   | reciprocity_preserving |     -0.0005 |      5 |   9 | 0.7539 |   1      |
| fro    | mushroom_body_1000   | degree_preserving      |     -0.01   |      4 |   9 | 0.5703 |   1      |
| fro    | mushroom_body_1000   | shuffled_weights       |     -0.0002 |      5 |   9 | 1      |   1      |
| fro    | mushroom_body_1000   | erdos_renyi            |     -0.0308 |      2 |   9 | 0.0586 |   0.2344 |
| fro    | mushroom_body_2000   | reciprocity_preserving |     -0.0107 |      4 |   9 | 0.5703 |   1      |
| fro    | mushroom_body_2000   | degree_preserving      |     -0.0119 |      4 |   9 | 0.4961 |   1      |
| fro    | mushroom_body_2000   | shuffled_weights       |      0.0052 |      6 |   9 | 0.3438 |   1      |
| fro    | mushroom_body_2000   | erdos_renyi            |     -0.0292 |      1 |   9 | 0.0195 |   0.0781 |
| fro    | mushroom_body_500    | reciprocity_preserving |     -0.0105 |      2 |   9 | 0.0781 |   0.3125 |
| fro    | mushroom_body_500    | degree_preserving      |     -0.01   |      4 |   9 | 0.1641 |   0.3281 |
| fro    | mushroom_body_500    | shuffled_weights       |      0.0113 |      6 |   9 | 0.1055 |   0.3164 |
| fro    | mushroom_body_500    | erdos_renyi            |     -0.0248 |      5 |   9 | 0.4258 |   0.4258 |
| fro    | sensorimotor_1000    | reciprocity_preserving |     -0.0661 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | sensorimotor_1000    | degree_preserving      |     -0.062  |      0 |   9 | 0.0039 |   0.0156 |
| fro    | sensorimotor_1000    | shuffled_weights       |     -0.0156 |      2 |   9 | 0.1211 |   0.1211 |
| fro    | sensorimotor_1000    | erdos_renyi            |     -0.062  |      0 |   9 | 0.0039 |   0.0156 |
| fro    | sensorimotor_2000    | reciprocity_preserving |     -0.022  |      1 |   9 | 0.0117 |   0.0352 |
| fro    | sensorimotor_2000    | degree_preserving      |     -0.0285 |      1 |   9 | 0.0078 |   0.0312 |
| fro    | sensorimotor_2000    | shuffled_weights       |     -0.01   |      2 |   9 | 0.1484 |   0.1484 |
| fro    | sensorimotor_2000    | erdos_renyi            |     -0.0235 |      2 |   9 | 0.0195 |   0.0391 |
| fro    | sensorimotor_500     | reciprocity_preserving |     -0.1035 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | sensorimotor_500     | degree_preserving      |     -0.1096 |      0 |   9 | 0.0039 |   0.0156 |
| fro    | sensorimotor_500     | shuffled_weights       |     -0.0211 |      3 |   9 | 0.0977 |   0.0977 |
| fro    | sensorimotor_500     | erdos_renyi            |     -0.1007 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_1000 | reciprocity_preserving |     -0.0537 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_1000 | degree_preserving      |     -0.0609 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_1000 | shuffled_weights       |     -0.0356 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_1000 | erdos_renyi            |     -0.0724 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_2000 | reciprocity_preserving |     -0.0515 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_2000 | degree_preserving      |     -0.0507 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_2000 | shuffled_weights       |     -0.0505 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_2000 | erdos_renyi            |     -0.0676 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_500  | reciprocity_preserving |     -0.0387 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_500  | degree_preserving      |     -0.0393 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_500  | shuffled_weights       |     -0.0194 |      0 |   9 | 0.0039 |   0.0156 |
| radius | central_complex_500  | erdos_renyi            |     -0.0507 |      0 |   9 | 0.0039 |   0.0156 |
| radius | mushroom_body_1000   | reciprocity_preserving |      0.0057 |      5 |   9 | 0.5469 |   1      |
| radius | mushroom_body_1000   | degree_preserving      |      0.0063 |      5 |   9 | 0.3008 |   0.9023 |
| radius | mushroom_body_1000   | shuffled_weights       |     -0.0012 |      4 |   9 | 0.8203 |   1      |
| radius | mushroom_body_1000   | erdos_renyi            |      0.0126 |      7 |   9 | 0.0391 |   0.1562 |
| radius | mushroom_body_2000   | reciprocity_preserving |     -0.0052 |      3 |   9 | 0.25   |   0.75   |
| radius | mushroom_body_2000   | degree_preserving      |      0.0002 |      5 |   9 | 0.9102 |   0.9102 |
| radius | mushroom_body_2000   | shuffled_weights       |     -0.0096 |      2 |   9 | 0.1289 |   0.5156 |
| radius | mushroom_body_2000   | erdos_renyi            |     -0.0035 |      4 |   9 | 0.3711 |   0.75   |
| radius | mushroom_body_500    | reciprocity_preserving |     -0.01   |      2 |   9 | 0.1484 |   0.5938 |
| radius | mushroom_body_500    | degree_preserving      |     -0.0075 |      4 |   9 | 0.6328 |   1      |
| radius | mushroom_body_500    | shuffled_weights       |      0.0112 |      6 |   9 | 0.1758 |   0.5938 |
| radius | mushroom_body_500    | erdos_renyi            |      0.0037 |      4 |   9 | 0.7109 |   1      |
| radius | sensorimotor_1000    | reciprocity_preserving |     -0.0553 |      0 |   9 | 0.0039 |   0.0156 |
| radius | sensorimotor_1000    | degree_preserving      |     -0.0468 |      1 |   9 | 0.0078 |   0.0234 |
| radius | sensorimotor_1000    | shuffled_weights       |     -0.0069 |      4 |   9 | 0.3594 |   0.3594 |
| radius | sensorimotor_1000    | erdos_renyi            |     -0.0498 |      1 |   9 | 0.0078 |   0.0234 |
| radius | sensorimotor_2000    | reciprocity_preserving |     -0.0264 |      2 |   9 | 0.0391 |   0.082  |
| radius | sensorimotor_2000    | degree_preserving      |     -0.0292 |      0 |   9 | 0.0039 |   0.0156 |
| radius | sensorimotor_2000    | shuffled_weights       |     -0.0056 |      2 |   9 | 0.1641 |   0.1641 |
| radius | sensorimotor_2000    | erdos_renyi            |     -0.0279 |      2 |   9 | 0.0273 |   0.082  |
| radius | sensorimotor_500     | reciprocity_preserving |     -0.0995 |      0 |   9 | 0.0039 |   0.0156 |
| radius | sensorimotor_500     | degree_preserving      |     -0.1002 |      0 |   9 | 0.0039 |   0.0156 |
| radius | sensorimotor_500     | shuffled_weights       |     -0.0194 |      3 |   9 | 0.0977 |   0.0977 |
| radius | sensorimotor_500     | erdos_renyi            |     -0.0976 |      0 |   9 | 0.0039 |   0.0156 |

## Gap (connectome - null) under each normalisation

|                                                    |     fro |   radius |   fro_minus_radius |
|:---------------------------------------------------|--------:|---------:|-------------------:|
| ('central_complex_1000', 'degree_preserving')      | -0.0608 |  -0.0609 |             0.0001 |
| ('central_complex_1000', 'erdos_renyi')            | -0.0667 |  -0.0724 |             0.0057 |
| ('central_complex_1000', 'reciprocity_preserving') | -0.0531 |  -0.0537 |             0.0006 |
| ('central_complex_1000', 'shuffled_weights')       | -0.0331 |  -0.0356 |             0.0025 |
| ('central_complex_2000', 'degree_preserving')      | -0.0436 |  -0.0507 |             0.0071 |
| ('central_complex_2000', 'erdos_renyi')            | -0.0638 |  -0.0676 |             0.0038 |
| ('central_complex_2000', 'reciprocity_preserving') | -0.0455 |  -0.0515 |             0.0059 |
| ('central_complex_2000', 'shuffled_weights')       | -0.0407 |  -0.0505 |             0.0098 |
| ('central_complex_500', 'degree_preserving')       | -0.0454 |  -0.0393 |            -0.0061 |
| ('central_complex_500', 'erdos_renyi')             | -0.0591 |  -0.0507 |            -0.0084 |
| ('central_complex_500', 'reciprocity_preserving')  | -0.052  |  -0.0387 |            -0.0133 |
| ('central_complex_500', 'shuffled_weights')        | -0.0258 |  -0.0194 |            -0.0063 |
| ('mushroom_body_1000', 'degree_preserving')        | -0.01   |   0.0063 |            -0.0163 |
| ('mushroom_body_1000', 'erdos_renyi')              | -0.0308 |   0.0126 |            -0.0434 |
| ('mushroom_body_1000', 'reciprocity_preserving')   | -0.0005 |   0.0057 |            -0.0062 |
| ('mushroom_body_1000', 'shuffled_weights')         | -0.0002 |  -0.0012 |             0.0011 |
| ('mushroom_body_2000', 'degree_preserving')        | -0.0119 |   0.0002 |            -0.0121 |
| ('mushroom_body_2000', 'erdos_renyi')              | -0.0292 |  -0.0035 |            -0.0256 |
| ('mushroom_body_2000', 'reciprocity_preserving')   | -0.0107 |  -0.0052 |            -0.0055 |
| ('mushroom_body_2000', 'shuffled_weights')         |  0.0052 |  -0.0096 |             0.0148 |
| ('mushroom_body_500', 'degree_preserving')         | -0.01   |  -0.0075 |            -0.0025 |
| ('mushroom_body_500', 'erdos_renyi')               | -0.0248 |   0.0037 |            -0.0285 |
| ('mushroom_body_500', 'reciprocity_preserving')    | -0.0105 |  -0.01   |            -0.0005 |
| ('mushroom_body_500', 'shuffled_weights')          |  0.0113 |   0.0112 |             0.0001 |
| ('sensorimotor_1000', 'degree_preserving')         | -0.062  |  -0.0468 |            -0.0153 |
| ('sensorimotor_1000', 'erdos_renyi')               | -0.062  |  -0.0498 |            -0.0122 |
| ('sensorimotor_1000', 'reciprocity_preserving')    | -0.0661 |  -0.0553 |            -0.0108 |
| ('sensorimotor_1000', 'shuffled_weights')          | -0.0156 |  -0.0069 |            -0.0086 |
| ('sensorimotor_2000', 'degree_preserving')         | -0.0285 |  -0.0292 |             0.0007 |
| ('sensorimotor_2000', 'erdos_renyi')               | -0.0235 |  -0.0279 |             0.0044 |
| ('sensorimotor_2000', 'reciprocity_preserving')    | -0.022  |  -0.0264 |             0.0044 |
| ('sensorimotor_2000', 'shuffled_weights')          | -0.01   |  -0.0056 |            -0.0043 |
| ('sensorimotor_500', 'degree_preserving')          | -0.1096 |  -0.1002 |            -0.0094 |
| ('sensorimotor_500', 'erdos_renyi')                | -0.1007 |  -0.0976 |            -0.0031 |
| ('sensorimotor_500', 'reciprocity_preserving')     | -0.1035 |  -0.0995 |            -0.0039 |
| ('sensorimotor_500', 'shuffled_weights')           | -0.0211 |  -0.0194 |            -0.0018 |

## Fraction of runs choosing the grid edge (rho=0.2 or 3.2)

|                                                              |   at_top |   at_bottom |
|:-------------------------------------------------------------|---------:|------------:|
| ('fro', 'central_complex_1000', 'connectome')                |     0.04 |        0.02 |
| ('fro', 'central_complex_1000', 'degree_preserving')         |     0    |        0    |
| ('fro', 'central_complex_1000', 'erdos_renyi')               |     0    |        0    |
| ('fro', 'central_complex_1000', 'no_recurrence')             |     0    |        1    |
| ('fro', 'central_complex_1000', 'reciprocity_preserving')    |     0    |        0    |
| ('fro', 'central_complex_1000', 'shuffled_weights')          |     0.02 |        0    |
| ('fro', 'central_complex_2000', 'connectome')                |     0    |        0.11 |
| ('fro', 'central_complex_2000', 'degree_preserving')         |     0    |        0    |
| ('fro', 'central_complex_2000', 'erdos_renyi')               |     0    |        0    |
| ('fro', 'central_complex_2000', 'no_recurrence')             |     0    |        1    |
| ('fro', 'central_complex_2000', 'reciprocity_preserving')    |     0    |        0.02 |
| ('fro', 'central_complex_2000', 'shuffled_weights')          |     0    |        0.02 |
| ('fro', 'central_complex_500', 'connectome')                 |     0.02 |        0.04 |
| ('fro', 'central_complex_500', 'degree_preserving')          |     0    |        0.02 |
| ('fro', 'central_complex_500', 'erdos_renyi')                |     0    |        0    |
| ('fro', 'central_complex_500', 'no_recurrence')              |     0    |        1    |
| ('fro', 'central_complex_500', 'reciprocity_preserving')     |     0    |        0    |
| ('fro', 'central_complex_500', 'shuffled_weights')           |     0    |        0    |
| ('fro', 'mushroom_body_1000', 'connectome')                  |     0    |        0.11 |
| ('fro', 'mushroom_body_1000', 'degree_preserving')           |     0.2  |        0.07 |
| ('fro', 'mushroom_body_1000', 'erdos_renyi')                 |     0.02 |        0.02 |
| ('fro', 'mushroom_body_1000', 'no_recurrence')               |     0    |        1    |
| ('fro', 'mushroom_body_1000', 'reciprocity_preserving')      |     0.04 |        0.07 |
| ('fro', 'mushroom_body_1000', 'shuffled_weights')            |     0    |        0.02 |
| ('fro', 'mushroom_body_2000', 'connectome')                  |     0    |        0.24 |
| ('fro', 'mushroom_body_2000', 'degree_preserving')           |     0.04 |        0.04 |
| ('fro', 'mushroom_body_2000', 'erdos_renyi')                 |     0    |        0    |
| ('fro', 'mushroom_body_2000', 'no_recurrence')               |     0    |        1    |
| ('fro', 'mushroom_body_2000', 'reciprocity_preserving')      |     0.07 |        0.09 |
| ('fro', 'mushroom_body_2000', 'shuffled_weights')            |     0    |        0.11 |
| ('fro', 'mushroom_body_500', 'connectome')                   |     0    |        0.04 |
| ('fro', 'mushroom_body_500', 'degree_preserving')            |     0.04 |        0.02 |
| ('fro', 'mushroom_body_500', 'erdos_renyi')                  |     0.13 |        0.04 |
| ('fro', 'mushroom_body_500', 'no_recurrence')                |     0    |        1    |
| ('fro', 'mushroom_body_500', 'reciprocity_preserving')       |     0    |        0.04 |
| ('fro', 'mushroom_body_500', 'shuffled_weights')             |     0    |        0.13 |
| ('fro', 'sensorimotor_1000', 'connectome')                   |     0.02 |        0.02 |
| ('fro', 'sensorimotor_1000', 'degree_preserving')            |     0    |        0    |
| ('fro', 'sensorimotor_1000', 'erdos_renyi')                  |     0    |        0    |
| ('fro', 'sensorimotor_1000', 'no_recurrence')                |     0    |        1    |
| ('fro', 'sensorimotor_1000', 'reciprocity_preserving')       |     0    |        0.02 |
| ('fro', 'sensorimotor_1000', 'shuffled_weights')             |     0    |        0    |
| ('fro', 'sensorimotor_2000', 'connectome')                   |     0    |        0.11 |
| ('fro', 'sensorimotor_2000', 'degree_preserving')            |     0    |        0.02 |
| ('fro', 'sensorimotor_2000', 'erdos_renyi')                  |     0    |        0    |
| ('fro', 'sensorimotor_2000', 'no_recurrence')                |     0    |        1    |
| ('fro', 'sensorimotor_2000', 'reciprocity_preserving')       |     0    |        0    |
| ('fro', 'sensorimotor_2000', 'shuffled_weights')             |     0    |        0.02 |
| ('fro', 'sensorimotor_500', 'connectome')                    |     0    |        0.09 |
| ('fro', 'sensorimotor_500', 'degree_preserving')             |     0    |        0    |
| ('fro', 'sensorimotor_500', 'erdos_renyi')                   |     0    |        0.02 |
| ('fro', 'sensorimotor_500', 'no_recurrence')                 |     0    |        1    |
| ('fro', 'sensorimotor_500', 'reciprocity_preserving')        |     0    |        0.02 |
| ('fro', 'sensorimotor_500', 'shuffled_weights')              |     0    |        0    |
| ('radius', 'central_complex_1000', 'connectome')             |     0.56 |        0.09 |
| ('radius', 'central_complex_1000', 'degree_preserving')      |     0    |        0    |
| ('radius', 'central_complex_1000', 'erdos_renyi')            |     0    |        0    |
| ('radius', 'central_complex_1000', 'no_recurrence')          |     0    |        1    |
| ('radius', 'central_complex_1000', 'reciprocity_preserving') |     0.04 |        0    |
| ('radius', 'central_complex_1000', 'shuffled_weights')       |     0.56 |        0    |
| ('radius', 'central_complex_2000', 'connectome')             |     0.6  |        0.02 |
| ('radius', 'central_complex_2000', 'degree_preserving')      |     0    |        0    |
| ('radius', 'central_complex_2000', 'erdos_renyi')            |     0    |        0    |
| ('radius', 'central_complex_2000', 'no_recurrence')          |     0    |        1    |
| ('radius', 'central_complex_2000', 'reciprocity_preserving') |     0.04 |        0    |
| ('radius', 'central_complex_2000', 'shuffled_weights')       |     0.51 |        0    |
| ('radius', 'central_complex_500', 'connectome')              |     0.51 |        0.04 |
| ('radius', 'central_complex_500', 'degree_preserving')       |     0    |        0    |
| ('radius', 'central_complex_500', 'erdos_renyi')             |     0    |        0    |
| ('radius', 'central_complex_500', 'no_recurrence')           |     0    |        1    |
| ('radius', 'central_complex_500', 'reciprocity_preserving')  |     0    |        0    |
| ('radius', 'central_complex_500', 'shuffled_weights')        |     0.27 |        0.02 |
| ('radius', 'mushroom_body_1000', 'connectome')               |     0.13 |        0    |
| ('radius', 'mushroom_body_1000', 'degree_preserving')        |     0    |        0    |
| ('radius', 'mushroom_body_1000', 'erdos_renyi')              |     0.31 |        0.02 |
| ('radius', 'mushroom_body_1000', 'no_recurrence')            |     0    |        1    |
| ('radius', 'mushroom_body_1000', 'reciprocity_preserving')   |     0.02 |        0    |
| ('radius', 'mushroom_body_1000', 'shuffled_weights')         |     0.04 |        0.02 |
| ('radius', 'mushroom_body_2000', 'connectome')               |     0.16 |        0    |
| ('radius', 'mushroom_body_2000', 'degree_preserving')        |     0.04 |        0    |
| ('radius', 'mushroom_body_2000', 'erdos_renyi')              |     0.16 |        0    |
| ('radius', 'mushroom_body_2000', 'no_recurrence')            |     0    |        1    |
| ('radius', 'mushroom_body_2000', 'reciprocity_preserving')   |     0.07 |        0    |
| ('radius', 'mushroom_body_2000', 'shuffled_weights')         |     0    |        0    |
| ('radius', 'mushroom_body_500', 'connectome')                |     0.09 |        0.02 |
| ('radius', 'mushroom_body_500', 'degree_preserving')         |     0    |        0    |
| ('radius', 'mushroom_body_500', 'erdos_renyi')               |     0.16 |        0    |
| ('radius', 'mushroom_body_500', 'no_recurrence')             |     0    |        1    |
| ('radius', 'mushroom_body_500', 'reciprocity_preserving')    |     0    |        0    |
| ('radius', 'mushroom_body_500', 'shuffled_weights')          |     0.04 |        0.04 |
| ('radius', 'sensorimotor_1000', 'connectome')                |     0.11 |        0    |
| ('radius', 'sensorimotor_1000', 'degree_preserving')         |     0    |        0    |
| ('radius', 'sensorimotor_1000', 'erdos_renyi')               |     0    |        0    |
| ('radius', 'sensorimotor_1000', 'no_recurrence')             |     0    |        1    |
| ('radius', 'sensorimotor_1000', 'reciprocity_preserving')    |     0    |        0    |
| ('radius', 'sensorimotor_1000', 'shuffled_weights')          |     0.02 |        0    |
| ('radius', 'sensorimotor_2000', 'connectome')                |     0.09 |        0    |
| ('radius', 'sensorimotor_2000', 'degree_preserving')         |     0    |        0    |
| ('radius', 'sensorimotor_2000', 'erdos_renyi')               |     0    |        0    |
| ('radius', 'sensorimotor_2000', 'no_recurrence')             |     0    |        1    |
| ('radius', 'sensorimotor_2000', 'reciprocity_preserving')    |     0    |        0    |
| ('radius', 'sensorimotor_2000', 'shuffled_weights')          |     0    |        0    |
| ('radius', 'sensorimotor_500', 'connectome')                 |     0.31 |        0    |
| ('radius', 'sensorimotor_500', 'degree_preserving')          |     0.02 |        0.04 |
| ('radius', 'sensorimotor_500', 'erdos_renyi')                |     0    |        0.02 |
| ('radius', 'sensorimotor_500', 'no_recurrence')              |     0    |        1    |
| ('radius', 'sensorimotor_500', 'reciprocity_preserving')     |     0    |        0    |
| ('radius', 'sensorimotor_500', 'shuffled_weights')           |     0    |        0    |

## Chosen rho and effective spectral radius (rho x unit_radius), median

|                                                              |   rho |   unit_radius |   eff_radius |   wiring_cost |
|:-------------------------------------------------------------|------:|--------------:|-------------:|--------------:|
| ('fro', 'central_complex_1000', 'connectome')                |  0.8  |          6.01 |         4.81 |       4177.53 |
| ('fro', 'central_complex_1000', 'degree_preserving')         |  1.3  |          1.16 |         1.45 |       6788.49 |
| ('fro', 'central_complex_1000', 'erdos_renyi')               |  1.3  |          1.03 |         1.34 |       6785.24 |
| ('fro', 'central_complex_1000', 'no_recurrence')             |  0.2  |          0    |         0    |          0    |
| ('fro', 'central_complex_1000', 'reciprocity_preserving')    |  1.1  |          1.53 |         1.69 |       5744.1  |
| ('fro', 'central_complex_1000', 'shuffled_weights')          |  1.1  |          3.19 |         3.5  |       5744.1  |
| ('fro', 'central_complex_2000', 'connectome')                |  0.5  |          7.55 |         3.77 |       5074.98 |
| ('fro', 'central_complex_2000', 'degree_preserving')         |  1.3  |          1.21 |         1.61 |      13194.9  |
| ('fro', 'central_complex_2000', 'erdos_renyi')               |  1.3  |          1.05 |         1.31 |      13191    |
| ('fro', 'central_complex_2000', 'no_recurrence')             |  0.2  |          0    |         0    |          0    |
| ('fro', 'central_complex_2000', 'reciprocity_preserving')    |  1.1  |          1.61 |         1.77 |      11165    |
| ('fro', 'central_complex_2000', 'shuffled_weights')          |  0.95 |          3.3  |         3.13 |       9642.46 |
| ('fro', 'central_complex_500', 'connectome')                 |  1.1  |          5.38 |         5.92 |       2663.94 |
| ('fro', 'central_complex_500', 'degree_preserving')          |  1.3  |          1.14 |         1.49 |       3148.29 |
| ('fro', 'central_complex_500', 'erdos_renyi')                |  1.3  |          1.04 |         1.36 |       3160.63 |
| ('fro', 'central_complex_500', 'no_recurrence')              |  0.2  |          0    |         0    |          0    |
| ('fro', 'central_complex_500', 'reciprocity_preserving')     |  1.1  |          1.53 |         1.64 |       2663.94 |
| ('fro', 'central_complex_500', 'shuffled_weights')           |  0.95 |          3.18 |         3.02 |       2300.67 |
| ('fro', 'mushroom_body_1000', 'connectome')                  |  0.5  |          4.15 |         2.08 |       1571.03 |
| ('fro', 'mushroom_body_1000', 'degree_preserving')           |  0.5  |          2.57 |         1.29 |       1571.03 |
| ('fro', 'mushroom_body_1000', 'erdos_renyi')                 |  2    |          2.86 |         5.6  |       5944.94 |
| ('fro', 'mushroom_body_1000', 'no_recurrence')               |  0.2  |          0    |         0    |          0    |
| ('fro', 'mushroom_body_1000', 'reciprocity_preserving')      |  0.5  |          2.52 |         1.35 |       1571.03 |
| ('fro', 'mushroom_body_1000', 'shuffled_weights')            |  0.5  |          3.8  |         1.9  |       1571.03 |
| ('fro', 'mushroom_body_2000', 'connectome')                  |  0.3  |          5.12 |         1.54 |       1924.81 |
| ('fro', 'mushroom_body_2000', 'degree_preserving')           |  0.8  |          3.52 |         2.77 |       5132.83 |
| ('fro', 'mushroom_body_2000', 'erdos_renyi')                 |  2    |          3    |         5.85 |      12242.8  |
| ('fro', 'mushroom_body_2000', 'no_recurrence')               |  0.2  |          0    |         0    |          0    |
| ('fro', 'mushroom_body_2000', 'reciprocity_preserving')      |  0.5  |          3.63 |         1.91 |       3208.02 |
| ('fro', 'mushroom_body_2000', 'shuffled_weights')            |  0.3  |          5.12 |         1.59 |       1924.81 |
| ('fro', 'mushroom_body_500', 'connectome')                   |  0.8  |          3.3  |         2.64 |       1064.39 |
| ('fro', 'mushroom_body_500', 'degree_preserving')            |  0.5  |          1.82 |         1.02 |        665.24 |
| ('fro', 'mushroom_body_500', 'erdos_renyi')                  |  2    |          2.41 |         4.94 |       2766.63 |
| ('fro', 'mushroom_body_500', 'no_recurrence')                |  0.2  |          0    |         0    |          0    |
| ('fro', 'mushroom_body_500', 'reciprocity_preserving')       |  0.8  |          1.83 |         1.46 |       1064.39 |
| ('fro', 'mushroom_body_500', 'shuffled_weights')             |  0.5  |          2.95 |         1.44 |        665.24 |
| ('fro', 'sensorimotor_1000', 'connectome')                   |  0.8  |          3.57 |         2.85 |       2414.62 |
| ('fro', 'sensorimotor_1000', 'degree_preserving')            |  1.1  |          1.21 |         1.32 |       3320.11 |
| ('fro', 'sensorimotor_1000', 'erdos_renyi')                  |  1.3  |          1.04 |         1.32 |       3841.32 |
| ('fro', 'sensorimotor_1000', 'no_recurrence')                |  0.2  |          0    |         0    |          0    |
| ('fro', 'sensorimotor_1000', 'reciprocity_preserving')       |  0.95 |          1.37 |         1.41 |       2867.36 |
| ('fro', 'sensorimotor_1000', 'shuffled_weights')             |  0.8  |          1.92 |         1.54 |       2414.62 |
| ('fro', 'sensorimotor_2000', 'connectome')                   |  0.5  |          3.6  |         1.8  |       3535.53 |
| ('fro', 'sensorimotor_2000', 'degree_preserving')            |  1.1  |          1.16 |         1.25 |       7778.16 |
| ('fro', 'sensorimotor_2000', 'erdos_renyi')                  |  1.1  |          1.02 |         1.19 |       7821.5  |
| ('fro', 'sensorimotor_2000', 'no_recurrence')                |  0.2  |          0    |         0    |          0    |
| ('fro', 'sensorimotor_2000', 'reciprocity_preserving')       |  0.95 |          1.3  |         1.42 |       6717.5  |
| ('fro', 'sensorimotor_2000', 'shuffled_weights')             |  0.8  |          2.09 |         1.84 |       5656.85 |
| ('fro', 'sensorimotor_500', 'connectome')                    |  0.8  |          3.49 |         2.79 |       1045.29 |
| ('fro', 'sensorimotor_500', 'degree_preserving')             |  0.95 |          1.22 |         1.3  |       1241.28 |
| ('fro', 'sensorimotor_500', 'erdos_renyi')                   |  1.1  |          1.01 |         1.11 |       1427.19 |
| ('fro', 'sensorimotor_500', 'no_recurrence')                 |  0.2  |          0    |         0    |          0    |
| ('fro', 'sensorimotor_500', 'reciprocity_preserving')        |  0.95 |          1.32 |         1.35 |       1241.28 |
| ('fro', 'sensorimotor_500', 'shuffled_weights')              |  0.8  |          2.14 |         1.58 |       1045.29 |
| ('radius', 'central_complex_1000', 'connectome')             |  3.2  |          1    |         3.2  |       2778.23 |
| ('radius', 'central_complex_1000', 'degree_preserving')      |  1.6  |          1    |         1.6  |       7208.57 |
| ('radius', 'central_complex_1000', 'erdos_renyi')            |  1.3  |          1    |         1.3  |       6636.11 |
| ('radius', 'central_complex_1000', 'no_recurrence')          |  0.2  |          0    |         0    |          0    |
| ('radius', 'central_complex_1000', 'reciprocity_preserving') |  2    |          1    |         2    |       5942.24 |
| ('radius', 'central_complex_1000', 'shuffled_weights')       |  3.2  |          1    |         3.2  |       4911.99 |
| ('radius', 'central_complex_2000', 'connectome')             |  3.2  |          1    |         3.2  |       4303.66 |
| ('radius', 'central_complex_2000', 'degree_preserving')      |  1.6  |          1    |         1.6  |      13129.7  |
| ('radius', 'central_complex_2000', 'erdos_renyi')            |  1.3  |          1    |         1.3  |      12749.3  |
| ('radius', 'central_complex_2000', 'no_recurrence')          |  0.2  |          0    |         0    |          0    |
| ('radius', 'central_complex_2000', 'reciprocity_preserving') |  1.6  |          1    |         1.6  |      10206.7  |
| ('radius', 'central_complex_2000', 'shuffled_weights')       |  3.2  |          1    |         3.2  |       9257.49 |
| ('radius', 'central_complex_500', 'connectome')              |  3.2  |          1    |         3.2  |       1441.08 |
| ('radius', 'central_complex_500', 'degree_preserving')       |  1.6  |          1    |         1.6  |       3207.63 |
| ('radius', 'central_complex_500', 'erdos_renyi')             |  1.3  |          1    |         1.3  |       3065.87 |
| ('radius', 'central_complex_500', 'no_recurrence')           |  0.2  |          0    |         0    |          0    |
| ('radius', 'central_complex_500', 'reciprocity_preserving')  |  1.6  |          1    |         1.6  |       2526.09 |
| ('radius', 'central_complex_500', 'shuffled_weights')        |  2.5  |          1    |         2.5  |       1854.9  |
| ('radius', 'mushroom_body_1000', 'connectome')               |  2.5  |          1    |         2.5  |       1892.19 |
| ('radius', 'mushroom_body_1000', 'degree_preserving')        |  1.3  |          1    |         1.3  |       1588.24 |
| ('radius', 'mushroom_body_1000', 'erdos_renyi')              |  1.6  |          1    |         1.6  |       1738.15 |
| ('radius', 'mushroom_body_1000', 'no_recurrence')            |  0.2  |          0    |         0    |          0    |
| ('radius', 'mushroom_body_1000', 'reciprocity_preserving')   |  1.3  |          1    |         1.3  |       1620.87 |
| ('radius', 'mushroom_body_1000', 'shuffled_weights')         |  1.6  |          1    |         1.6  |       1323.21 |
| ('radius', 'mushroom_body_2000', 'connectome')               |  2    |          1    |         2    |       2505.81 |
| ('radius', 'mushroom_body_2000', 'degree_preserving')        |  1.3  |          1    |         1.3  |       2368.27 |
| ('radius', 'mushroom_body_2000', 'erdos_renyi')              |  1.6  |          1    |         1.6  |       3337.6  |
| ('radius', 'mushroom_body_2000', 'no_recurrence')            |  0.2  |          0    |         0    |          0    |
| ('radius', 'mushroom_body_2000', 'reciprocity_preserving')   |  1.3  |          1    |         1.3  |       2303.89 |
| ('radius', 'mushroom_body_2000', 'shuffled_weights')         |  1.6  |          1    |         1.6  |       2054.22 |
| ('radius', 'mushroom_body_500', 'connectome')                |  2    |          1    |         2    |        806.81 |
| ('radius', 'mushroom_body_500', 'degree_preserving')         |  1.1  |          1    |         1.1  |        806.07 |
| ('radius', 'mushroom_body_500', 'erdos_renyi')               |  1.6  |          1    |         1.6  |        896.65 |
| ('radius', 'mushroom_body_500', 'no_recurrence')             |  0.2  |          0    |         0    |          0    |
| ('radius', 'mushroom_body_500', 'reciprocity_preserving')    |  1.3  |          1    |         1.3  |        915.73 |
| ('radius', 'mushroom_body_500', 'shuffled_weights')          |  1.3  |          1    |         1.3  |        614.82 |
| ('radius', 'sensorimotor_1000', 'connectome')                |  2    |          1    |         2    |       1691.8  |
| ('radius', 'sensorimotor_1000', 'degree_preserving')         |  1.3  |          1    |         1.3  |       3359.83 |
| ('radius', 'sensorimotor_1000', 'erdos_renyi')               |  1.3  |          1    |         1.3  |       3604.75 |
| ('radius', 'sensorimotor_1000', 'no_recurrence')             |  0.2  |          0    |         0    |          0    |
| ('radius', 'sensorimotor_1000', 'reciprocity_preserving')    |  1.3  |          1    |         1.3  |       3052.35 |
| ('radius', 'sensorimotor_1000', 'shuffled_weights')          |  1.3  |          1    |         1.3  |       2041.72 |
| ('radius', 'sensorimotor_2000', 'connectome')                |  1.6  |          1    |         1.6  |       3139.83 |
| ('radius', 'sensorimotor_2000', 'degree_preserving')         |  1.3  |          1    |         1.3  |       7706.1  |
| ('radius', 'sensorimotor_2000', 'erdos_renyi')               |  1.3  |          1    |         1.3  |       8358.39 |
| ('radius', 'sensorimotor_2000', 'no_recurrence')             |  0.2  |          0    |         0    |          0    |
| ('radius', 'sensorimotor_2000', 'reciprocity_preserving')    |  1.3  |          1    |         1.3  |       7038.01 |
| ('radius', 'sensorimotor_2000', 'shuffled_weights')          |  1.6  |          1    |         1.6  |       5542.96 |
| ('radius', 'sensorimotor_500', 'connectome')                 |  2    |          1    |         2    |        749.63 |
| ('radius', 'sensorimotor_500', 'degree_preserving')          |  1.3  |          1    |         1.3  |       1192.96 |
| ('radius', 'sensorimotor_500', 'erdos_renyi')                |  1.1  |          1    |         1.1  |       1420.39 |
| ('radius', 'sensorimotor_500', 'no_recurrence')              |  0.2  |          0    |         0    |          0    |
| ('radius', 'sensorimotor_500', 'reciprocity_preserving')     |  1.1  |          1    |         1.1  |       1124.39 |
| ('radius', 'sensorimotor_500', 'shuffled_weights')           |  1.6  |          1    |         1.6  |       1000.09 |
