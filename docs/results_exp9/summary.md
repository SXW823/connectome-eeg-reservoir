# Experiment 9: is input -> readout path length the cause of the deficit?

## Clean accuracy

| subnet               |   connectome |   hops_short_sham |   hops_fixed |   hops_fixed_q4 |   hops_short |   hops_free |   degree_preserving |
|:---------------------|-------------:|------------------:|-------------:|----------------:|-------------:|------------:|--------------------:|
| central_complex_1000 |        0.547 |             0.553 |        0.569 |           0.585 |        0.552 |       0.57  |               0.608 |
| central_complex_2000 |        0.563 |             0.559 |        0.572 |           0.582 |        0.566 |       0.59  |               0.606 |
| central_complex_500  |        0.536 |             0.546 |        0.552 |           0.55  |        0.555 |       0.557 |               0.581 |
| sensorimotor_1000    |        0.552 |             0.558 |        0.563 |           0.572 |        0.597 |       0.602 |               0.615 |
| sensorimotor_2000    |        0.598 |             0.592 |        0.595 |           0.606 |        0.595 |       0.61  |               0.627 |
| sensorimotor_500     |        0.504 |             0.507 |        0.513 |           0.514 |        0.597 |       0.6   |               0.613 |

## Paired contrasts

| level       | unit                 | contrast      | wiring            | reference         |    diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |   gap_closed |
|:------------|:---------------------|:--------------|:------------------|:------------------|--------:|--------:|--------:|-------:|----:|-------:|---------:|-------------:|
| region mean | central_complex      | fixed         | hops_fixed        | connectome        |  0.0157 |  0.0096 |  0.022  |      8 |   9 | 0.0078 |   0.0156 |       0.3143 |
| region mean | sensorimotor         | fixed         | hops_fixed        | connectome        |  0.0055 | -0.0041 |  0.0139 |      5 |   9 | 0.3594 |   0.3594 |       0.0817 |
| region mean | central_complex      | fixed_q4      | hops_fixed_q4     | connectome        |  0.0235 |  0.0157 |  0.0316 |      9 |   9 | 0.0039 |   0.0078 |       0.4709 |
| region mean | sensorimotor         | fixed_q4      | hops_fixed_q4     | connectome        |  0.0127 |  0.0063 |  0.0218 |      9 |   9 | 0.0039 |   0.0078 |       0.1908 |
| region mean | central_complex      | fixed_vs_free | hops_fixed        | hops_free         | -0.0079 | -0.0128 | -0.0027 |      2 |   9 | 0.0273 |   0.0273 |     nan      |
| region mean | sensorimotor         | fixed_vs_free | hops_fixed        | hops_free         | -0.0472 | -0.0687 | -0.0307 |      0 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | central_complex      | free          | hops_free         | connectome        |  0.0236 |  0.0165 |  0.0307 |      9 |   9 | 0.0039 |   0.0078 |       0.4719 |
| region mean | sensorimotor         | free          | hops_free         | connectome        |  0.0527 |  0.0401 |  0.0673 |      9 |   9 | 0.0039 |   0.0078 |       0.7896 |
| region mean | central_complex      | gap           | degree_preserving | connectome        |  0.0499 |  0.0354 |  0.0641 |      9 |   9 | 0.0039 |   0.0078 |       1      |
| region mean | sensorimotor         | gap           | degree_preserving | connectome        |  0.0667 |  0.0506 |  0.0848 |      9 |   9 | 0.0039 |   0.0078 |       1      |
| region mean | central_complex      | short         | hops_short        | connectome        |  0.0089 |  0.0054 |  0.0127 |      9 |   9 | 0.0039 |   0.0078 |       0.1788 |
| region mean | sensorimotor         | short         | hops_short        | connectome        |  0.0451 |  0.0308 |  0.0595 |      9 |   9 | 0.0039 |   0.0078 |       0.6751 |
| region mean | central_complex      | short_sham    | hops_short_sham   | connectome        |  0.0043 |  0.0011 |  0.0074 |      6 |   9 | 0.0391 |   0.0781 |       0.0855 |
| region mean | sensorimotor         | short_sham    | hops_short_sham   | connectome        |  0.0008 | -0.0039 |  0.0064 |      3 |   9 | 0.8438 |   0.8438 |       0.0123 |
| region mean | central_complex      | short_vs_all  | hops_short        | degree_preserving | -0.041  | -0.0561 | -0.0271 |      0 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | sensorimotor         | short_vs_all  | hops_short        | degree_preserving | -0.0217 | -0.0272 | -0.0161 |      0 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | central_complex      | short_vs_sham | hops_short        | hops_short_sham   |  0.0047 |  0.0019 |  0.0074 |      7 |   9 | 0.0391 |   0.0391 |     nan      |
| region mean | sensorimotor         | short_vs_sham | hops_short        | hops_short_sham   |  0.0442 |  0.0299 |  0.0595 |      9 |   9 | 0.0039 |   0.0078 |     nan      |
| subnet      | central_complex_1000 | fixed         | hops_fixed        | connectome        |  0.0216 |  0.0113 |  0.0309 |      8 |   9 | 0.0078 |   0.0469 |       0.3553 |
| subnet      | central_complex_2000 | fixed         | hops_fixed        | connectome        |  0.0093 | -0.0002 |  0.0204 |      6 |   9 | 0.1758 |   0.7031 |       0.2142 |
| subnet      | central_complex_500  | fixed         | hops_fixed        | connectome        |  0.0161 |  0.0054 |  0.0276 |      7 |   9 | 0.0273 |   0.1367 |       0.3554 |
| subnet      | sensorimotor_1000    | fixed         | hops_fixed        | connectome        |  0.0105 | -0.0054 |  0.0265 |      6 |   9 | 0.25   |   0.75   |       0.1692 |
| subnet      | sensorimotor_2000    | fixed         | hops_fixed        | connectome        | -0.0032 | -0.012  |  0.0061 |      4 |   9 | 0.5156 |   0.75   |      -0.1108 |
| subnet      | sensorimotor_500     | fixed         | hops_fixed        | connectome        |  0.009  | -0.002  |  0.021  |      6 |   9 | 0.3008 |   0.75   |       0.0823 |
| subnet      | central_complex_1000 | fixed_q4      | hops_fixed_q4     | connectome        |  0.0377 |  0.0234 |  0.0528 |      9 |   9 | 0.0039 |   0.0234 |       0.6193 |
| subnet      | central_complex_2000 | fixed_q4      | hops_fixed_q4     | connectome        |  0.0189 |  0.0055 |  0.032  |      7 |   9 | 0.0312 |   0.1562 |       0.4336 |
| subnet      | central_complex_500  | fixed_q4      | hops_fixed_q4     | connectome        |  0.014  |  0.0011 |  0.0252 |      7 |   9 | 0.0742 |   0.2969 |       0.3078 |
| subnet      | sensorimotor_1000    | fixed_q4      | hops_fixed_q4     | connectome        |  0.0199 |  0.0028 |  0.042  |      6 |   9 | 0.0977 |   0.2969 |       0.3209 |
| subnet      | sensorimotor_2000    | fixed_q4      | hops_fixed_q4     | connectome        |  0.0079 | -0.0026 |  0.021  |      7 |   9 | 0.2031 |   0.4062 |       0.2784 |
| subnet      | sensorimotor_500     | fixed_q4      | hops_fixed_q4     | connectome        |  0.0103 | -0.0039 |  0.0226 |      6 |   9 | 0.2031 |   0.4062 |       0.0943 |
| subnet      | central_complex_1000 | fixed_vs_free | hops_fixed        | hops_free         | -0.001  | -0.011  |  0.0077 |      5 |   9 | 1      |   1      |     nan      |
| subnet      | central_complex_2000 | fixed_vs_free | hops_fixed        | hops_free         | -0.0178 | -0.0263 | -0.0084 |      2 |   9 | 0.0195 |   0.0781 |     nan      |
| subnet      | central_complex_500  | fixed_vs_free | hops_fixed        | hops_free         | -0.0048 | -0.0135 |  0.0039 |      4 |   9 | 0.5117 |   1      |     nan      |
| subnet      | sensorimotor_1000    | fixed_vs_free | hops_fixed        | hops_free         | -0.0394 | -0.0616 | -0.0218 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | sensorimotor_2000    | fixed_vs_free | hops_fixed        | hops_free         | -0.0154 | -0.0249 | -0.0059 |      2 |   9 | 0.0391 |   0.1172 |     nan      |
| subnet      | sensorimotor_500     | fixed_vs_free | hops_fixed        | hops_free         | -0.087  | -0.1247 | -0.0562 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_1000 | free          | hops_free         | connectome        |  0.0226 |  0.0126 |  0.0344 |      9 |   9 | 0.0039 |   0.0234 |       0.3718 |
| subnet      | central_complex_2000 | free          | hops_free         | connectome        |  0.0272 |  0.0181 |  0.037  |      9 |   9 | 0.0039 |   0.0234 |       0.623  |
| subnet      | central_complex_500  | free          | hops_free         | connectome        |  0.0209 |  0.0132 |  0.0294 |      9 |   9 | 0.0039 |   0.0234 |       0.4609 |
| subnet      | sensorimotor_1000    | free          | hops_free         | connectome        |  0.0498 |  0.0336 |  0.0681 |      9 |   9 | 0.0039 |   0.0234 |       0.8035 |
| subnet      | sensorimotor_2000    | free          | hops_free         | connectome        |  0.0122 |  0.0015 |  0.0228 |      7 |   9 | 0.0742 |   0.0742 |       0.427  |
| subnet      | sensorimotor_500     | free          | hops_free         | connectome        |  0.0961 |  0.068  |  0.1259 |      9 |   9 | 0.0039 |   0.0234 |       0.8761 |
| subnet      | central_complex_1000 | gap           | degree_preserving | connectome        |  0.0608 |  0.0441 |  0.0768 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | central_complex_2000 | gap           | degree_preserving | connectome        |  0.0436 |  0.0282 |  0.0586 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | central_complex_500  | gap           | degree_preserving | connectome        |  0.0454 |  0.0272 |  0.0646 |      8 |   9 | 0.0078 |   0.0234 |       1      |
| subnet      | sensorimotor_1000    | gap           | degree_preserving | connectome        |  0.062  |  0.0427 |  0.0834 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | sensorimotor_2000    | gap           | degree_preserving | connectome        |  0.0285 |  0.0173 |  0.0392 |      8 |   9 | 0.0078 |   0.0234 |       1      |
| subnet      | sensorimotor_500     | gap           | degree_preserving | connectome        |  0.1096 |  0.0802 |  0.1438 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | central_complex_1000 | short         | hops_short        | connectome        |  0.0049 | -0.0021 |  0.0109 |      7 |   9 | 0.2031 |   0.6094 |       0.0799 |
| subnet      | central_complex_2000 | short         | hops_short        | connectome        |  0.0031 | -0.0032 |  0.0097 |      5 |   9 | 0.6523 |   1      |       0.0708 |
| subnet      | central_complex_500  | short         | hops_short        | connectome        |  0.0188 |  0.013  |  0.0252 |      9 |   9 | 0.0039 |   0.0234 |       0.415  |
| subnet      | sensorimotor_1000    | short         | hops_short        | connectome        |  0.0446 |  0.0265 |  0.0634 |      8 |   9 | 0.0078 |   0.0312 |       0.7189 |
| subnet      | sensorimotor_2000    | short         | hops_short        | connectome        | -0.0028 | -0.0127 |  0.0072 |      4 |   9 | 0.5703 |   1      |      -0.0973 |
| subnet      | sensorimotor_500     | short         | hops_short        | connectome        |  0.0934 |  0.068  |  0.1205 |      9 |   9 | 0.0039 |   0.0234 |       0.8515 |
| subnet      | central_complex_1000 | short_sham    | hops_short_sham   | connectome        |  0.0059 | -0.0001 |  0.012  |      6 |   9 | 0.1484 |   0.5938 |       0.0964 |
| subnet      | central_complex_2000 | short_sham    | hops_short_sham   | connectome        | -0.0035 | -0.0109 |  0.0035 |      4 |   9 | 0.4961 |   0.9922 |      -0.0796 |
| subnet      | central_complex_500  | short_sham    | hops_short_sham   | connectome        |  0.0104 |  0.0052 |  0.0165 |      9 |   9 | 0.0039 |   0.0234 |       0.2296 |
| subnet      | sensorimotor_1000    | short_sham    | hops_short_sham   | connectome        |  0.006  | -0.0039 |  0.0182 |      5 |   9 | 0.6328 |   0.9922 |       0.097  |
| subnet      | sensorimotor_2000    | short_sham    | hops_short_sham   | connectome        | -0.0065 | -0.013  | -0.0005 |      3 |   9 | 0.1016 |   0.5078 |      -0.227  |
| subnet      | sensorimotor_500     | short_sham    | hops_short_sham   | connectome        |  0.0029 | -0.0021 |  0.0076 |      6 |   9 | 0.2891 |   0.8672 |       0.0267 |
| subnet      | central_complex_1000 | short_vs_all  | hops_short        | degree_preserving | -0.0559 | -0.0707 | -0.0402 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_2000 | short_vs_all  | hops_short        | degree_preserving | -0.0405 | -0.0562 | -0.0248 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_500  | short_vs_all  | hops_short        | degree_preserving | -0.0265 | -0.0463 | -0.01   |      2 |   9 | 0.0195 |   0.0391 |     nan      |
| subnet      | sensorimotor_1000    | short_vs_all  | hops_short        | degree_preserving | -0.0174 | -0.0255 | -0.0092 |      1 |   9 | 0.0078 |   0.0234 |     nan      |
| subnet      | sensorimotor_2000    | short_vs_all  | hops_short        | degree_preserving | -0.0313 | -0.038  | -0.0252 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | sensorimotor_500     | short_vs_all  | hops_short        | degree_preserving | -0.0163 | -0.0265 | -0.007  |      2 |   9 | 0.0195 |   0.0391 |     nan      |
| subnet      | central_complex_1000 | short_vs_sham | hops_short        | hops_short_sham   | -0.001  | -0.0074 |  0.0052 |      4 |   9 | 0.7344 |   1      |     nan      |
| subnet      | central_complex_2000 | short_vs_sham | hops_short        | hops_short_sham   |  0.0066 | -0.0039 |  0.016  |      6 |   9 | 0.25   |   0.75   |     nan      |
| subnet      | central_complex_500  | short_vs_sham | hops_short        | hops_short_sham   |  0.0084 |  0.0021 |  0.0164 |      8 |   9 | 0.043  |   0.1719 |     nan      |
| subnet      | sensorimotor_1000    | short_vs_sham | hops_short        | hops_short_sham   |  0.0386 |  0.0215 |  0.0542 |      8 |   9 | 0.0117 |   0.0586 |     nan      |
| subnet      | sensorimotor_2000    | short_vs_sham | hops_short        | hops_short_sham   |  0.0037 | -0.0069 |  0.014  |      5 |   9 | 0.5469 |   1      |     nan      |
| subnet      | sensorimotor_500     | short_vs_sham | hops_short        | hops_short_sham   |  0.0904 |  0.068  |  0.1162 |      9 |   9 | 0.0039 |   0.0234 |     nan      |

## Dynamics at each wiring's tuned hyperparameters

|                                               |   rho |   eff_radius |   active_frac |   pr_all |   pr_out |   pr_feat |   mc_out |
|:----------------------------------------------|------:|-------------:|--------------:|---------:|---------:|----------:|---------:|
| ('central_complex_1000', 'connectome')        | 0.922 |        5.547 |         0.641 |    4.54  |    6.739 |     5.339 |    4.94  |
| ('central_complex_1000', 'degree_preserving') | 1.372 |        1.582 |         0.99  |    7.27  |    8.893 |     7.267 |    2.387 |
| ('central_complex_1000', 'hops_fixed')        | 1.117 |        4.378 |         0.885 |    3.18  |    6.863 |     4.496 |    5.558 |
| ('central_complex_1000', 'hops_fixed_q4')     | 1.304 |        3.739 |         0.963 |    6.696 |    8.57  |     6.425 |    4.212 |
| ('central_complex_1000', 'hops_free')         | 1.172 |        4.981 |         0.912 |    5.396 |    8.145 |     6.357 |    5.017 |
| ('central_complex_1000', 'hops_short')        | 0.931 |        5.607 |         0.668 |    4.133 |    6.101 |     4.662 |    4.813 |
| ('central_complex_1000', 'hops_short_sham')   | 1.08  |        6.006 |         0.736 |    3.453 |    6.859 |     4.885 |    5.122 |
| ('central_complex_2000', 'connectome')        | 0.672 |        5.073 |         0.685 |    6.401 |    8.071 |     6.075 |    5.118 |
| ('central_complex_2000', 'degree_preserving') | 1.343 |        1.642 |         0.984 |    9.055 |    9.181 |     7.667 |    1.152 |
| ('central_complex_2000', 'hops_fixed')        | 1.054 |        4.269 |         0.899 |    5.366 |    7.684 |     5.646 |    5.431 |
| ('central_complex_2000', 'hops_fixed_q4')     | 1.152 |        3.865 |         0.935 |    7.275 |    7.817 |     5.964 |    4.638 |
| ('central_complex_2000', 'hops_free')         | 0.989 |        4.228 |         0.918 |    6.628 |    7.948 |     5.918 |    5.589 |
| ('central_complex_2000', 'hops_short')        | 0.646 |        4.863 |         0.702 |    6.848 |    8.608 |     6.63  |    5.147 |
| ('central_complex_2000', 'hops_short_sham')   | 0.643 |        4.537 |         0.705 |    6.796 |    8.473 |     6.984 |    5.448 |
| ('central_complex_500', 'connectome')         | 1.074 |        5.776 |         0.648 |    3.78  |    6.311 |     5.277 |    5.011 |
| ('central_complex_500', 'degree_preserving')  | 1.274 |        1.61  |         0.945 |    6.75  |    7.423 |     6.133 |    3.161 |
| ('central_complex_500', 'hops_fixed')         | 0.998 |        4.987 |         0.78  |    5.776 |    6.32  |     5.385 |    4.222 |
| ('central_complex_500', 'hops_fixed_q4')      | 1.12  |        3.917 |         0.857 |    5.792 |    5.202 |     4.114 |    3.816 |
| ('central_complex_500', 'hops_free')          | 0.878 |        4.032 |         0.742 |    4.318 |    6.081 |     5.195 |    4.338 |
| ('central_complex_500', 'hops_short')         | 0.972 |        5.222 |         0.652 |    3.74  |    6.24  |     5.347 |    5.049 |
| ('central_complex_500', 'hops_short_sham')    | 0.919 |        4.805 |         0.661 |    4.034 |    6.262 |     5.482 |    4.915 |
| ('sensorimotor_1000', 'connectome')           | 0.787 |        2.808 |         0.225 |    8.016 |    2.514 |     2.257 |    1.976 |
| ('sensorimotor_1000', 'degree_preserving')    | 1.063 |        1.272 |         0.751 |    8.826 |    6.014 |     4.789 |    2.842 |
| ('sensorimotor_1000', 'hops_fixed')           | 0.643 |        1.622 |         0.189 |    7.633 |    2.465 |     2.388 |    1.761 |
| ('sensorimotor_1000', 'hops_fixed_q4')        | 0.606 |        1.744 |         0.194 |    6.482 |    2.072 |     1.902 |    2.054 |
| ('sensorimotor_1000', 'hops_free')            | 0.748 |        1.77  |         0.464 |    6.941 |    2.975 |     2.63  |    3.003 |
| ('sensorimotor_1000', 'hops_short')           | 0.559 |        1.593 |         0.255 |    7.303 |    2.861 |     2.552 |    2.586 |
| ('sensorimotor_1000', 'hops_short_sham')      | 0.715 |        2.448 |         0.204 |    8.024 |    2.638 |     2.273 |    2.06  |
| ('sensorimotor_2000', 'connectome')           | 0.522 |        1.882 |         0.188 |    6.827 |    2.574 |     2.303 |    2.121 |
| ('sensorimotor_2000', 'degree_preserving')    | 1.046 |        1.214 |         0.754 |   10.623 |    8.052 |     6.563 |    3.028 |
| ('sensorimotor_2000', 'hops_fixed')           | 0.926 |        3.127 |         0.368 |    4.005 |    2.046 |     1.68  |    2.793 |
| ('sensorimotor_2000', 'hops_fixed_q4')        | 0.919 |        2.604 |         0.423 |    3.733 |    1.685 |     1.445 |    2.602 |
| ('sensorimotor_2000', 'hops_free')            | 0.874 |        1.759 |         0.598 |    6.767 |    3.38  |     2.841 |    2.984 |
| ('sensorimotor_2000', 'hops_short')           | 0.561 |        1.861 |         0.272 |    7.488 |    2.461 |     2.073 |    2.935 |
| ('sensorimotor_2000', 'hops_short_sham')      | 0.565 |        2.028 |         0.197 |    6.582 |    2.469 |     2.217 |    2.307 |
| ('sensorimotor_500', 'connectome')            | 0.678 |        2.363 |         0.201 |    7.689 |    1.878 |     1.809 |    1.376 |
| ('sensorimotor_500', 'degree_preserving')     | 1.017 |        1.18  |         0.641 |    7.628 |    4.901 |     4.143 |    3.132 |
| ('sensorimotor_500', 'hops_fixed')            | 0.593 |        1.544 |         0.166 |    6.44  |    1.513 |     1.503 |    1.484 |
| ('sensorimotor_500', 'hops_fixed_q4')         | 0.604 |        1.515 |         0.166 |    7.399 |    1.702 |     1.681 |    1.307 |
| ('sensorimotor_500', 'hops_free')             | 0.728 |        1.686 |         0.376 |    7.126 |    2.955 |     2.585 |    2.576 |
| ('sensorimotor_500', 'hops_short')            | 0.706 |        2.282 |         0.225 |    7.548 |    2.683 |     2.562 |    2.161 |
| ('sensorimotor_500', 'hops_short_sham')       | 0.715 |        2.422 |         0.2   |    7.519 |    1.673 |     1.615 |    1.511 |

## Edges moved and path length

|                                               |   edges_moved |   hops_in_out |   unit_radius_fro |
|:----------------------------------------------|--------------:|--------------:|------------------:|
| ('central_complex_1000', 'connectome')        |         0     |         2.434 |             6.015 |
| ('central_complex_1000', 'degree_preserving') |         0.861 |         2.1   |             1.154 |
| ('central_complex_1000', 'hops_fixed')        |         0.3   |         2.33  |             3.922 |
| ('central_complex_1000', 'hops_fixed_q4')     |         0.497 |         2.23  |             2.87  |
| ('central_complex_1000', 'hops_free')         |         0.3   |         2.172 |             4.242 |
| ('central_complex_1000', 'hops_short')        |         0.04  |         2.284 |             6.019 |
| ('central_complex_1000', 'hops_short_sham')   |         0.04  |         2.39  |             5.564 |
| ('central_complex_2000', 'connectome')        |         0     |         2.373 |             7.547 |
| ('central_complex_2000', 'degree_preserving') |         0.921 |         1.998 |             1.22  |
| ('central_complex_2000', 'hops_fixed')        |         0.4   |         2.216 |             4.048 |
| ('central_complex_2000', 'hops_fixed_q4')     |         0.621 |         2.123 |             3.358 |
| ('central_complex_2000', 'hops_free')         |         0.4   |         2.061 |             4.278 |
| ('central_complex_2000', 'hops_short')        |         0.039 |         2.268 |             7.525 |
| ('central_complex_2000', 'hops_short_sham')   |         0.04  |         2.314 |             7.063 |
| ('central_complex_500', 'connectome')         |         0     |         2.455 |             5.378 |
| ('central_complex_500', 'degree_preserving')  |         0.747 |         2.146 |             1.265 |
| ('central_complex_500', 'hops_fixed')         |         0.173 |         2.367 |             4.995 |
| ('central_complex_500', 'hops_fixed_q4')      |         0.354 |         2.293 |             3.491 |
| ('central_complex_500', 'hops_free')          |         0.173 |         2.234 |             4.592 |
| ('central_complex_500', 'hops_short')         |         0.039 |         2.256 |             5.372 |
| ('central_complex_500', 'hops_short_sham')    |         0.04  |         2.404 |             5.232 |
| ('sensorimotor_1000', 'connectome')           |         0     |         3.657 |             3.568 |
| ('sensorimotor_1000', 'degree_preserving')    |         0.925 |         2.27  |             1.197 |
| ('sensorimotor_1000', 'hops_fixed')           |         0.489 |         3.634 |             2.525 |
| ('sensorimotor_1000', 'hops_fixed_q4')        |         0.694 |         3.505 |             2.876 |
| ('sensorimotor_1000', 'hops_free')            |         0.488 |         2.385 |             2.371 |
| ('sensorimotor_1000', 'hops_short')           |         0.039 |         2.607 |             2.843 |
| ('sensorimotor_1000', 'hops_short_sham')      |         0.04  |         3.655 |             3.408 |
| ('sensorimotor_2000', 'connectome')           |         0     |         3.571 |             3.603 |
| ('sensorimotor_2000', 'degree_preserving')    |         0.948 |         2.378 |             1.162 |
| ('sensorimotor_2000', 'hops_fixed')           |         0.637 |         3.515 |             3.393 |
| ('sensorimotor_2000', 'hops_fixed_q4')        |         0.791 |         3.358 |             2.848 |
| ('sensorimotor_2000', 'hops_free')            |         0.637 |         2.401 |             2.011 |
| ('sensorimotor_2000', 'hops_short')           |         0.039 |         2.666 |             3.285 |
| ('sensorimotor_2000', 'hops_short_sham')      |         0.04  |         3.565 |             3.593 |
| ('sensorimotor_500', 'connectome')            |         0     |         3.776 |             3.486 |
| ('sensorimotor_500', 'degree_preserving')     |         0.889 |         2.132 |             1.162 |
| ('sensorimotor_500', 'hops_fixed')            |         0.323 |         3.739 |             2.611 |
| ('sensorimotor_500', 'hops_fixed_q4')         |         0.544 |         3.68  |             2.518 |
| ('sensorimotor_500', 'hops_free')             |         0.323 |         2.377 |             2.329 |
| ('sensorimotor_500', 'hops_short')            |         0.039 |         2.598 |             3.213 |
| ('sensorimotor_500', 'hops_short_sham')       |         0.04  |         3.744 |             3.389 |

