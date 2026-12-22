# Experiment 14 protocol: the main comparisons with CSP refitted inside every tuning fold

Written on 2026-12-22, before any run listed here. Prompted by a second review of the preprint draft.

## Why

In all earlier runs CSP and z-scores were fitted once on all training trials, before the cross-validation folds were split. No test trial was involved, but the
cross-validation scores that choose the hyperparameters are optimistic, and the choice may favour some wirings.

## Known before this protocol

A check on BCI IV 2a (500 neurons, seeds 0-2, `docs/csp_folds/`) kept the sensorimotor results and the central complex gap, but the gain from shuffled weights on the
central complex fell from 3.2 to 1.5 points (p .24). Those 189 runs are part of the grid below. Nothing else has been run with refitting.

## Runs (215 tasks, `slurm/submit_exp14.sh`)

BCI IV 2a (9 subjects), Zhou et al. (20) and High-Gamma (14); sensorimotor 500 and 1000 neurons, central complex 500, 1000 and 2000; seeds 0-4. Wirings: connectome,
degree_preserving, shuffled_weights, hops_short, and hops_short_sham on sensorimotor. The only change is that CSP and z-scores are refitted on the training part of every
fold; folds, 66-point grid, Frobenius norm, final fit on all training trials and the test are as before. The tuning simulates the reservoir in single precision.

## Tests

The gaps and P1-P4 of experiments 11 and 12 with the same units, thresholds and verdict rule: two-sided Wilcoxon over subjects, Holm over P1-P4 within each data set.
Differences are rounded to 9 decimals first, so that ties are detected.

## Consequence for the paper

* The refitted runs become the main numbers (abstract, main table, Figure 1, replications), whatever they are, and the earlier ones are reported next to them.
* The frozen verdicts of experiments 11 and 12 stay on record as obtained; the verdict with refitting is reported beside each. This is not a new replication.
* A claim is kept as a finding if its verdict is positive on both BCI IV 2a and High-Gamma, called unclear if on one, and withdrawn if on neither. The limits
  from experiment 13 (glutamate sign, disjoint input and readout) apply in any case.
* Not rerun, and marked in the paper as based on the earlier tuning: the ruled-out candidates, the secondary analyses, sensorimotor 2000 and experiment 13.

No accuracy is looked at before all 215 tasks are complete. Failed tasks are rerun with identical settings.
