# CSP and z-scores fitted before or inside the cross-validation folds

The main runs fit CSP and z-scores once on all training trials, so the cross-validation scores used for tuning are optimistic (the test trials
are never involved). Here both are refitted inside every fold and all hyperparameters are tuned again on the same 66-point grid. The final fit and
the test are unchanged. BCI IV 2a, 500 neurons, seeds 0-2; the comparison uses the recorded main runs with the same subjects and seeds.

Same hyperparameters chosen in 18% of 189 runs.

## Contrasts on the test session (points, subject means over seeds 0-2, 95% bootstrap CI, uncorrected two-sided Wilcoxon)

| subnet              | contrast                       | fitted                       |    diff |   ci_lo |   ci_hi |   wins |   n |      p |
|:--------------------|:-------------------------------|:-----------------------------|--------:|--------:|--------:|-------:|----:|-------:|
| sensorimotor_500    | degree_preserving - connectome | before the split (main runs) | 10.6096 |  7.8704 | 13.2587 |      9 |   9 | 0.0039 |
| sensorimotor_500    | degree_preserving - connectome | inside each fold             | 10.4938 |  8.333  | 13.0273 |      9 |   9 | 0.0039 |
| sensorimotor_500    | degree_preserving - connectome | change                       | -0.1157 | -1.6204 |  1.5435 |      4 |   9 | 0.8828 |
| sensorimotor_500    | hops_short - hops_short_sham   | before the split (main runs) |  8.4748 |  6.6358 | 10.3266 |      9 |   9 | 0.0039 |
| sensorimotor_500    | hops_short - hops_short_sham   | inside each fold             |  8.0504 |  6.5072 |  9.6454 |      9 |   9 | 0.0039 |
| sensorimotor_500    | hops_short - hops_short_sham   | change                       | -0.4244 | -1.8522 |  0.9131 |      4 |   9 | 0.7344 |
| central_complex_500 | degree_preserving - connectome | before the split (main runs) |  3.8966 |  1.9933 |  6.1732 |      8 |   9 | 0.0078 |
| central_complex_500 | degree_preserving - connectome | inside each fold             |  3.4851 |  1.7104 |  5.144  |      8 |   9 | 0.0117 |
| central_complex_500 | degree_preserving - connectome | change                       | -0.4115 | -1.6847 |  0.9774 |      3 |   9 | 0.4766 |
| central_complex_500 | shuffled_weights - connectome  | before the split (main runs) |  3.2022 |  1.929  |  4.4882 |      9 |   9 | 0.0039 |
| central_complex_500 | shuffled_weights - connectome  | inside each fold             |  1.4918 |  0.0125 |  2.971  |      5 |   9 | 0.2383 |
| central_complex_500 | shuffled_weights - connectome  | change                       | -1.7104 | -3.1125 | -0.3469 |      2 |   9 | 0.0938 |

## Mean accuracy (%): test and best cross-validation score, main runs and refitted

|                                              |   test, main |   test, refitted |   CV, main |   CV, refitted |
|:---------------------------------------------|-------------:|-----------------:|-----------:|---------------:|
| ('central_complex_500', 'connectome')        |        53.56 |            53.95 |      59.67 |          58.2  |
| ('central_complex_500', 'degree_preserving') |        57.46 |            57.43 |      64.42 |          63.01 |
| ('central_complex_500', 'shuffled_weights')  |        56.76 |            55.44 |      61.88 |          60.11 |
| ('sensorimotor_500', 'connectome')           |        50.69 |            50.77 |      57.3  |          56.66 |
| ('sensorimotor_500', 'degree_preserving')    |        61.3  |            61.27 |      68.2  |          65.35 |
| ('sensorimotor_500', 'hops_short')           |        59.68 |            58.71 |      66.22 |          64.18 |
| ('sensorimotor_500', 'hops_short_sham')      |        51.21 |            50.66 |      57.79 |          56.33 |
