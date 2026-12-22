# Experiment 10: weight placement and direct synapses

## Clean accuracy

| subnet               |   connectome |   weights_pre |   weights_post |   shuffled_weights |   flat |   hops_short |   direct_short |   hops_short_shuffled |   degree_preserving |   degree_preserving_flat |
|:---------------------|-------------:|--------------:|---------------:|-------------------:|-------:|-------------:|---------------:|----------------------:|--------------------:|-------------------------:|
| central_complex_1000 |        0.547 |         0.576 |          0.573 |              0.58  |  0.558 |        0.552 |          0.555 |                 0.58  |               0.608 |                    0.609 |
| central_complex_2000 |        0.563 |         0.585 |          0.588 |              0.603 |  0.593 |        0.566 |          0.565 |                 0.596 |               0.606 |                    0.611 |
| central_complex_500  |        0.536 |         0.556 |          0.552 |              0.562 |  0.537 |        0.555 |          0.541 |                 0.565 |               0.581 |                    0.584 |
| sensorimotor_1000    |        0.552 |         0.574 |          0.578 |              0.568 |  0.561 |        0.597 |          0.596 |                 0.605 |               0.615 |                    0.618 |
| sensorimotor_2000    |        0.598 |         0.604 |          0.605 |              0.608 |  0.602 |        0.595 |          0.595 |                 0.611 |               0.627 |                    0.619 |
| sensorimotor_500     |        0.504 |         0.538 |          0.536 |              0.525 |  0.516 |        0.597 |          0.589 |                 0.602 |               0.613 |                    0.608 |

## Paired contrasts

| level       | unit                 | contrast                | wiring                 | reference         |    diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |   gap_closed |
|:------------|:---------------------|:------------------------|:-----------------------|:------------------|--------:|--------:|--------:|-------:|----:|-------:|---------:|-------------:|
| region mean | central_complex      | direct                  | direct_short           | connectome        |  0.0052 | -0      |  0.0114 |      5 |   9 | 0.25   |   0.25   |       0.1041 |
| region mean | sensorimotor         | direct                  | direct_short           | connectome        |  0.0421 |  0.0307 |  0.0545 |      9 |   9 | 0.0039 |   0.0078 |       0.6312 |
| region mean | central_complex      | direct_vs_all           | direct_short           | degree_preserving | -0.0447 | -0.0616 | -0.0285 |      0 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | sensorimotor         | direct_vs_all           | direct_short           | degree_preserving | -0.0246 | -0.0341 | -0.0148 |      1 |   9 | 0.0078 |   0.0078 |     nan      |
| region mean | central_complex      | flat                    | flat                   | connectome        |  0.0138 |  0.0097 |  0.0181 |      9 |   9 | 0.0039 |   0.0078 |       0.2772 |
| region mean | sensorimotor         | flat                    | flat                   | connectome        |  0.0081 |  0.0015 |  0.0159 |      6 |   9 | 0.0742 |   0.0742 |       0.1218 |
| region mean | central_complex      | flat_gap                | degree_preserving_flat | flat              |  0.039  |  0.026  |  0.052  |      9 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | sensorimotor         | flat_gap                | degree_preserving_flat | flat              |  0.0554 |  0.0388 |  0.0744 |      9 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | central_complex      | gap                     | degree_preserving      | connectome        |  0.0499 |  0.0354 |  0.0641 |      9 |   9 | 0.0039 |   0.0078 |       1      |
| region mean | sensorimotor         | gap                     | degree_preserving      | connectome        |  0.0667 |  0.0506 |  0.0848 |      9 |   9 | 0.0039 |   0.0078 |       1      |
| region mean | central_complex      | gap_change              | gap                    | flat_gap          |  0.0109 |  0.0067 |  0.0148 |      8 |   9 | 0.0078 |   0.0156 |     nan      |
| region mean | sensorimotor         | gap_change              | gap                    | flat_gap          |  0.0114 |  0.0034 |  0.0217 |      8 |   9 | 0.0195 |   0.0195 |     nan      |
| region mean | central_complex      | post                    | weights_post           | connectome        |  0.0224 |  0.0167 |  0.028  |      9 |   9 | 0.0039 |   0.0078 |       0.4493 |
| region mean | sensorimotor         | post                    | weights_post           | connectome        |  0.0215 |  0.014  |  0.0295 |      9 |   9 | 0.0039 |   0.0078 |       0.3222 |
| region mean | central_complex      | pre                     | weights_pre            | connectome        |  0.0238 |  0.016  |  0.0341 |      9 |   9 | 0.0039 |   0.0078 |       0.4766 |
| region mean | sensorimotor         | pre                     | weights_pre            | connectome        |  0.0207 |  0.0139 |  0.0279 |      9 |   9 | 0.0039 |   0.0078 |       0.3102 |
| region mean | central_complex      | short                   | hops_short             | connectome        |  0.0089 |  0.0054 |  0.0126 |      9 |   9 | 0.0039 |   0.0078 |       0.1788 |
| region mean | sensorimotor         | short                   | hops_short             | connectome        |  0.0451 |  0.031  |  0.0598 |      9 |   9 | 0.0039 |   0.0078 |       0.6751 |
| region mean | central_complex      | short_shuffled          | hops_short_shuffled    | connectome        |  0.032  |  0.0227 |  0.0411 |      9 |   9 | 0.0039 |   0.0078 |       0.6414 |
| region mean | sensorimotor         | short_shuffled          | hops_short_shuffled    | connectome        |  0.0544 |  0.0413 |  0.0696 |      9 |   9 | 0.0039 |   0.0078 |       0.8154 |
| region mean | central_complex      | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.0179 | -0.0251 | -0.0104 |      1 |   9 | 0.0078 |   0.0078 |     nan      |
| region mean | sensorimotor         | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.0123 | -0.0165 | -0.0082 |      0 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | central_complex      | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0231 |  0.0153 |  0.0314 |      9 |   9 | 0.0039 |   0.0078 |     nan      |
| region mean | sensorimotor         | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0094 |  0.0042 |  0.0139 |      8 |   9 | 0.0195 |   0.0195 |     nan      |
| region mean | central_complex      | shuffled                | shuffled_weights       | connectome        |  0.0332 |  0.0242 |  0.0413 |      9 |   9 | 0.0039 |   0.0078 |       0.6646 |
| region mean | sensorimotor         | shuffled                | shuffled_weights       | connectome        |  0.0156 |  0.0059 |  0.0252 |      8 |   9 | 0.0195 |   0.0195 |       0.2331 |
| subnet      | central_complex_1000 | direct                  | direct_short           | connectome        |  0.0076 | -0.0005 |  0.0164 |      7 |   9 | 0.1719 |   0.6875 |       0.1256 |
| subnet      | central_complex_2000 | direct                  | direct_short           | connectome        |  0.0028 | -0.0068 |  0.011  |      5 |   9 | 0.4258 |   1      |       0.0637 |
| subnet      | central_complex_500  | direct                  | direct_short           | connectome        |  0.0052 | -0.0043 |  0.0152 |      5 |   9 | 0.4961 |   1      |       0.1139 |
| subnet      | sensorimotor_1000    | direct                  | direct_short           | connectome        |  0.0437 |  0.0271 |  0.0624 |      9 |   9 | 0.0039 |   0.0234 |       0.704  |
| subnet      | sensorimotor_2000    | direct                  | direct_short           | connectome        | -0.0028 | -0.0132 |  0.0086 |      4 |   9 | 0.6758 |   1      |      -0.0973 |
| subnet      | sensorimotor_500     | direct                  | direct_short           | connectome        |  0.0855 |  0.0589 |  0.116  |      9 |   9 | 0.0039 |   0.0234 |       0.7797 |
| subnet      | central_complex_1000 | direct_vs_all           | direct_short           | degree_preserving | -0.0532 | -0.0692 | -0.0353 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_2000 | direct_vs_all           | direct_short           | degree_preserving | -0.0408 | -0.0613 | -0.0226 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_500  | direct_vs_all           | direct_short           | degree_preserving | -0.0402 | -0.0597 | -0.0231 |      1 |   9 | 0.0078 |   0.0234 |     nan      |
| subnet      | sensorimotor_1000    | direct_vs_all           | direct_short           | degree_preserving | -0.0184 | -0.0295 | -0.0056 |      2 |   9 | 0.0391 |   0.0391 |     nan      |
| subnet      | sensorimotor_2000    | direct_vs_all           | direct_short           | degree_preserving | -0.0313 | -0.0471 | -0.0185 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | sensorimotor_500     | direct_vs_all           | direct_short           | degree_preserving | -0.0242 | -0.0347 | -0.0137 |      0 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_1000 | flat                    | flat                   | connectome        |  0.0102 |  0.006  |  0.0141 |      9 |   9 | 0.0039 |   0.0234 |       0.1675 |
| subnet      | central_complex_2000 | flat                    | flat                   | connectome        |  0.0302 |  0.0222 |  0.038  |      9 |   9 | 0.0039 |   0.0234 |       0.6938 |
| subnet      | central_complex_500  | flat                    | flat                   | connectome        |  0.0011 | -0.0061 |  0.0084 |      4 |   9 | 0.8438 |   1      |       0.0238 |
| subnet      | sensorimotor_1000    | flat                    | flat                   | connectome        |  0.0086 | -0.0066 |  0.025  |      6 |   9 | 0.4453 |   1      |       0.1393 |
| subnet      | sensorimotor_2000    | flat                    | flat                   | connectome        |  0.0036 | -0.0062 |  0.0131 |      6 |   9 | 0.5703 |   1      |       0.127  |
| subnet      | sensorimotor_500     | flat                    | flat                   | connectome        |  0.0121 | -0.0004 |  0.0254 |      6 |   9 | 0.1641 |   0.6562 |       0.1105 |
| subnet      | central_complex_1000 | flat_gap                | degree_preserving_flat | flat              |  0.0519 |  0.0369 |  0.0667 |      9 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_2000 | flat_gap                | degree_preserving_flat | flat              |  0.0184 |  0.0064 |  0.0288 |      7 |   9 | 0.0273 |   0.0273 |     nan      |
| subnet      | central_complex_500  | flat_gap                | degree_preserving_flat | flat              |  0.0466 |  0.0306 |  0.0634 |      9 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | sensorimotor_1000    | flat_gap                | degree_preserving_flat | flat              |  0.0564 |  0.0314 |  0.0835 |      8 |   9 | 0.0078 |   0.0234 |     nan      |
| subnet      | sensorimotor_2000    | flat_gap                | degree_preserving_flat | flat              |  0.0174 |  0.0083 |  0.0271 |      8 |   9 | 0.0078 |   0.0234 |     nan      |
| subnet      | sensorimotor_500     | flat_gap                | degree_preserving_flat | flat              |  0.0924 |  0.0644 |  0.1262 |      9 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_1000 | gap                     | degree_preserving      | connectome        |  0.0608 |  0.0444 |  0.0765 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | central_complex_2000 | gap                     | degree_preserving      | connectome        |  0.0436 |  0.0284 |  0.0583 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | central_complex_500  | gap                     | degree_preserving      | connectome        |  0.0454 |  0.0269 |  0.0644 |      8 |   9 | 0.0078 |   0.0234 |       1      |
| subnet      | sensorimotor_1000    | gap                     | degree_preserving      | connectome        |  0.062  |  0.0434 |  0.084  |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | sensorimotor_2000    | gap                     | degree_preserving      | connectome        |  0.0285 |  0.0171 |  0.039  |      8 |   9 | 0.0078 |   0.0234 |       1      |
| subnet      | sensorimotor_500     | gap                     | degree_preserving      | connectome        |  0.1096 |  0.0796 |  0.1429 |      9 |   9 | 0.0039 |   0.0234 |       1      |
| subnet      | central_complex_1000 | gap_change              | gap                    | flat_gap          |  0.0089 |  0.0021 |  0.0151 |      8 |   9 | 0.0742 |   0.3711 |     nan      |
| subnet      | central_complex_2000 | gap_change              | gap                    | flat_gap          |  0.0252 |  0.0171 |  0.0336 |      9 |   9 | 0.0039 |   0.0234 |     nan      |
| subnet      | central_complex_500  | gap_change              | gap                    | flat_gap          | -0.0012 | -0.0136 |  0.0087 |      5 |   9 | 0.8203 |   1      |     nan      |
| subnet      | sensorimotor_1000    | gap_change              | gap                    | flat_gap          |  0.0056 | -0.0141 |  0.0271 |      5 |   9 | 0.707  |   1      |     nan      |
| subnet      | sensorimotor_2000    | gap_change              | gap                    | flat_gap          |  0.0112 |  0.0002 |  0.0226 |      7 |   9 | 0.0977 |   0.3906 |     nan      |
| subnet      | sensorimotor_500     | gap_change              | gap                    | flat_gap          |  0.0173 |  0.0008 |  0.0346 |      6 |   9 | 0.0977 |   0.3906 |     nan      |
| subnet      | central_complex_1000 | post                    | weights_post           | connectome        |  0.026  |  0.0194 |  0.0331 |      9 |   9 | 0.0039 |   0.0234 |       0.4277 |
| subnet      | central_complex_2000 | post                    | weights_post           | connectome        |  0.0255 |  0.0148 |  0.0353 |      9 |   9 | 0.0039 |   0.0234 |       0.5858 |
| subnet      | central_complex_500  | post                    | weights_post           | connectome        |  0.0157 |  0.0068 |  0.0252 |      8 |   9 | 0.0195 |   0.0391 |       0.3469 |
| subnet      | sensorimotor_1000    | post                    | weights_post           | connectome        |  0.0257 |  0.0139 |  0.039  |      9 |   9 | 0.0039 |   0.0234 |       0.4142 |
| subnet      | sensorimotor_2000    | post                    | weights_post           | connectome        |  0.0069 | -0.0011 |  0.0155 |      6 |   9 | 0.1641 |   0.1641 |       0.2405 |
| subnet      | sensorimotor_500     | post                    | weights_post           | connectome        |  0.0319 |  0.0155 |  0.0492 |      8 |   9 | 0.0078 |   0.0234 |       0.2913 |
| subnet      | central_complex_1000 | pre                     | weights_pre            | connectome        |  0.0285 |  0.0166 |  0.041  |      9 |   9 | 0.0039 |   0.0234 |       0.4683 |
| subnet      | central_complex_2000 | pre                     | weights_pre            | connectome        |  0.0225 |  0.011  |  0.0353 |      8 |   9 | 0.0117 |   0.0469 |       0.515  |
| subnet      | central_complex_500  | pre                     | weights_pre            | connectome        |  0.0204 |  0.0063 |  0.034  |      7 |   9 | 0.0391 |   0.1172 |       0.4507 |
| subnet      | sensorimotor_1000    | pre                     | weights_pre            | connectome        |  0.0215 |  0.0049 |  0.0412 |      8 |   9 | 0.0547 |   0.1172 |       0.3458 |
| subnet      | sensorimotor_2000    | pre                     | weights_pre            | connectome        |  0.0063 |  0      |  0.0138 |      5 |   9 | 0.3164 |   0.3164 |       0.2189 |
| subnet      | sensorimotor_500     | pre                     | weights_pre            | connectome        |  0.0344 |  0.019  |  0.05   |      8 |   9 | 0.0078 |   0.0391 |       0.3139 |
| subnet      | central_complex_1000 | short                   | hops_short             | connectome        |  0.0049 | -0.0018 |  0.011  |      7 |   9 | 0.2031 |   0.6094 |       0.0799 |
| subnet      | central_complex_2000 | short                   | hops_short             | connectome        |  0.0031 | -0.0032 |  0.0099 |      5 |   9 | 0.6523 |   1      |       0.0708 |
| subnet      | central_complex_500  | short                   | hops_short             | connectome        |  0.0188 |  0.0128 |  0.0251 |      9 |   9 | 0.0039 |   0.0234 |       0.415  |
| subnet      | sensorimotor_1000    | short                   | hops_short             | connectome        |  0.0446 |  0.0263 |  0.064  |      8 |   9 | 0.0078 |   0.0312 |       0.7189 |
| subnet      | sensorimotor_2000    | short                   | hops_short             | connectome        | -0.0028 | -0.0127 |  0.0072 |      4 |   9 | 0.5703 |   1      |      -0.0973 |
| subnet      | sensorimotor_500     | short                   | hops_short             | connectome        |  0.0934 |  0.0677 |  0.1191 |      9 |   9 | 0.0039 |   0.0234 |       0.8515 |
| subnet      | central_complex_1000 | short_shuffled          | hops_short_shuffled    | connectome        |  0.033  |  0.0209 |  0.0457 |      9 |   9 | 0.0039 |   0.0234 |       0.5431 |
| subnet      | central_complex_2000 | short_shuffled          | hops_short_shuffled    | connectome        |  0.0337 |  0.0195 |  0.0473 |      8 |   9 | 0.0078 |   0.0234 |       0.7735 |
| subnet      | central_complex_500  | short_shuffled          | hops_short_shuffled    | connectome        |  0.0293 |  0.021  |  0.037  |      9 |   9 | 0.0039 |   0.0234 |       0.6463 |
| subnet      | sensorimotor_1000    | short_shuffled          | hops_short_shuffled    | connectome        |  0.0522 |  0.0309 |  0.0758 |      8 |   9 | 0.0078 |   0.0234 |       0.8408 |
| subnet      | sensorimotor_2000    | short_shuffled          | hops_short_shuffled    | connectome        |  0.0125 |  0.0011 |  0.0232 |      8 |   9 | 0.0742 |   0.0742 |       0.4378 |
| subnet      | sensorimotor_500     | short_shuffled          | hops_short_shuffled    | connectome        |  0.0986 |  0.0749 |  0.1227 |      9 |   9 | 0.0039 |   0.0234 |       0.8994 |
| subnet      | central_complex_1000 | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.0278 | -0.035  | -0.0187 |      0 |   9 | 0.0078 |   0.0469 |     nan      |
| subnet      | central_complex_2000 | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.0099 | -0.0167 | -0.0035 |      1 |   9 | 0.0273 |   0.082  |     nan      |
| subnet      | central_complex_500  | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.016  | -0.0346 | -0.0012 |      2 |   9 | 0.0977 |   0.1953 |     nan      |
| subnet      | sensorimotor_1000    | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.0099 | -0.0189 |  0.0003 |      2 |   9 | 0.1289 |   0.1953 |     nan      |
| subnet      | sensorimotor_2000    | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.016  | -0.0252 | -0.0069 |      1 |   9 | 0.0117 |   0.0586 |     nan      |
| subnet      | sensorimotor_500     | short_shuffled_vs_all   | hops_short_shuffled    | degree_preserving | -0.011  | -0.0206 | -0.0034 |      1 |   9 | 0.0195 |   0.0781 |     nan      |
| subnet      | central_complex_1000 | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0282 |  0.0158 |  0.0397 |      8 |   9 | 0.0078 |   0.0469 |     nan      |
| subnet      | central_complex_2000 | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0306 |  0.0156 |  0.0451 |      8 |   9 | 0.0078 |   0.0469 |     nan      |
| subnet      | central_complex_500  | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0105 |  0.0041 |  0.0166 |      8 |   9 | 0.0195 |   0.0586 |     nan      |
| subnet      | sensorimotor_1000    | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0076 | -0.0021 |  0.0183 |      5 |   9 | 0.3125 |   0.625  |     nan      |
| subnet      | sensorimotor_2000    | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0153 |  0.0079 |  0.024  |      8 |   9 | 0.0078 |   0.0469 |     nan      |
| subnet      | sensorimotor_500     | short_shuffled_vs_short | hops_short_shuffled    | hops_short        |  0.0052 | -0.0027 |  0.014  |      5 |   9 | 0.3438 |   0.625  |     nan      |
| subnet      | central_complex_1000 | shuffled                | shuffled_weights       | connectome        |  0.0331 |  0.0235 |  0.042  |      9 |   9 | 0.0039 |   0.0234 |       0.5444 |
| subnet      | central_complex_2000 | shuffled                | shuffled_weights       | connectome        |  0.0407 |  0.0237 |  0.0576 |      8 |   9 | 0.0078 |   0.0312 |       0.9327 |
| subnet      | central_complex_500  | shuffled                | shuffled_weights       | connectome        |  0.0258 |  0.017  |  0.0344 |      9 |   9 | 0.0039 |   0.0234 |       0.568  |
| subnet      | sensorimotor_1000    | shuffled                | shuffled_weights       | connectome        |  0.0156 |  0.0005 |  0.0336 |      7 |   9 | 0.1211 |   0.293  |       0.2512 |
| subnet      | sensorimotor_2000    | shuffled                | shuffled_weights       | connectome        |  0.01   | -0.0004 |  0.0206 |      6 |   9 | 0.1484 |   0.293  |       0.3486 |
| subnet      | sensorimotor_500     | shuffled                | shuffled_weights       | connectome        |  0.0211 |  0.0025 |  0.0414 |      6 |   9 | 0.0977 |   0.293  |       0.1928 |

