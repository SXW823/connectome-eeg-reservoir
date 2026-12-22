# Experiment 13 protocol: two design choices behind the claims

Written on 2026-12-22, before any run listed here. Prompted by a review of the preprint draft.

## Why

1. **Overlap.** On the central complex, 44 / 48 / 28% of the readout neurons (500 / 1000 / 2000) also receive EEG directly. Without any
   recurrent connection these subnetworks still reach 50% accuracy. The claim "the placement of strong synapses costs accuracy on the
   central complex" was tested only with this shortcut present.
2. **Sign of glutamate.** Glutamate is treated as inhibitory (the convention of Shiu et al. 2024). This was never varied.

## Known before this protocol

* Without overlap on BCI IV 2a (experiment 7), the random graph still beats the connectome: +2.4 points, 9 of 9 subjects, half of the
  original gap. Shuffling the weights **inside the dense core only** did nothing there (-0.1, experiment 8), so a null result is a real
  possibility.
* `shuffled_weights` and `hops_short` have never been scored without overlap, on any data set. Nothing on High-Gamma without overlap, and nothing
  with excitatory glutamate, has been run.

## Runs (114 tasks, `slurm/submit_exp13.sh`)

Settings as in experiments 9-12: Frobenius norm, the same 66-point grid, 5 seeds, last 15% of the trial, output neurons.

| part | data | subnets | wirings |
|---|---|---|---|
| A | BCI IV 2a, 9 subjects | central_complex_dio 500, 1000, 2000 | shuffled_weights, hops_short (connectome and degree_preserving: experiment 7) |
| B | High-Gamma, 14 subjects | central_complex_dio 500, 1000, 2000 | connectome, degree_preserving, shuffled_weights, hops_short |
| C | BCI IV 2a, 9 subjects | glutamate excitatory: sensorimotor 500, 1000; central_complex 500, 1000, 2000 | connectome, degree_preserving, plus hops_short and hops_short_sham (sensorimotor) or shuffled_weights (central complex) |

## Primary tests

`shuffled_weights - connectome` without overlap, averaged over the three sizes and five seeds, subject as unit, two-sided Wilcoxon,
Holm over the two: **O1** BCI IV 2a, **O2** High-Gamma. Differences are rounded to 9 decimals first, so that ties are detected.

## Decision rule and consequence for the paper

* Both positive with Holm p < .05: the weight-placement claim **survives** the removal of the overlap.
* One only: **unclear**; the paper says on which data set it holds and limits the claim.
* None: it **does not survive**; the paper limits the claim to subnetworks in which input and readout overlap, in the abstract too.

This does not touch the verdicts of experiments 11 and 12, and is not a third replication attempt: the subjects have been used before.
Part C is descriptive: for each contrast the paper reports the difference, interval and uncorrected p, whatever they are.
Secondary: the gap itself, shuffled_weights - hops_short, single sizes, share of the gap closed.
No accuracy is looked at before all 114 tasks are complete.
