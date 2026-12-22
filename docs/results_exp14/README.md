# Experiment 14: main comparisons with CSP refitted inside every tuning fold (BlueBEAR, 2026-12-22)

**Both claims are kept, and every verdict is the same as with the earlier tuning.** The earlier runs fitted CSP and z-scores on all training trials before the
cross-validation folds were split. No test data were involved, but the scores that choose the hyperparameters were optimistic.

Protocol, committed before any run: `docs/exp14_protocol.md`. All 215 tasks completed at the first attempt (155 core hours), and no accuracy was read before that. Raw runs:
`bluebear_results_exp14/`. Reproduce: `python scripts/analyze_exp14.py --runs bluebear_results_exp14`. Full tables: `summary.md`.

## Differences in points, earlier -> corrected tuning

| test | BCI IV 2a (9) | Zhou et al. (20) | High-Gamma (14) |
|---|---|---|---|
| sensorimotor gap | 8.6 -> **7.8** | 2.9 -> 3.1 | 7.6 -> **7.5** |
| P1 shorter paths - control | 6.5 -> **6.2** | 1.7 -> 1.9 | 6.2 -> **6.2** |
| P3 shorter paths - shuffled weights | 5.1 -> **3.9** | 0.5 -> 1.1 | 4.0 -> **4.2** |
| central complex gap | 5.0 -> **4.4** | 1.1 -> 0.9 | 2.9 -> **3.7** |
| P2 shuffled weights - connectome | 3.3 -> **2.7** | 0.5 -> 0.7 | 2.0 -> **2.2** |
| P4 shuffled weights - shorter paths | 2.4 -> **2.6** | 0.5 -> 0.8 | 1.7 -> **1.7** |
| Holm p of P1-P4, corrected | .016-.023 | .16-.17 | .001-.003 |

* Shorter paths close 74% (66-81%) of the sensorimotor gap on BCI IV 2a and 85% (74-94%) on High-Gamma. Shuffled weights close 60% (46-79%) and 59% (50-70%) of the central complex gap.
* **The weight effect depends on size.** At 500 / 1000 / 2000 neurons it is 0.8 / 2.9 / 4.3 points on BCI IV 2a and 0.9 / 2.3 / 3.3 on High-Gamma, and not significant at 500 on either (p .46, .07).
  The drop that prompted this experiment (`docs/csp_folds/`, 500 neurons) is confined to that size.
* On sensorimotor subnetworks of 1000 neurons, shorter paths beat shuffled weights by only 1.7 points on BCI IV 2a (p .20).
* On BCI IV 2a the corrected differences are mostly smaller. For P3 the change is -1.2 points (p .01, uncorrected).
* Exact and approximate Wilcoxon p values give the same verdicts.

## Limits

* The same subjects as before: this is not a new replication.
* Not repeated: mushroom body, ruled-out candidates, secondary analyses, sensorimotor 2000, experiment 13. The limits found in experiment 13 still apply.
