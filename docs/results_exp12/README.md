# Experiment 12: second frozen replication, High-Gamma Dataset (BlueBEAR, 2026-12-22)

**Both mechanism claims replicated under the unchanged criteria.** Sensorimotor subnets lose because of long input -> readout paths, central complex subnets because of where
the strong synapses sit. Together with experiment 11, where neither claim replicated on data that mostly could not be decoded, the score is one
of two replications.

Protocol, committed before any download: `docs/exp12_protocol.md`. All 14 subjects passed the decodability gate (CSP+LDA inside the training part 0.60-0.90), and the
gate was committed before submission, so results with and without it are the same. Raw runs: `bluebear_results_exp12/` (84/84 tasks, jobs 65328938-42 and 65328945, no
reruns). Reproduce: `python scripts/analyze_exp12.py --runs bluebear_results_exp12`. Full tables: `summary.md`.

## Verdict (points; two-sided Wilcoxon over subjects, Holm over P1-P4)

| test | original, 9 subjects | exp 11, 20 subjects | **exp 12, 14 subjects** | subjects in the predicted direction | p, Holm |
|---|---|---|---|---|---|
| sensorimotor gap (precondition) | +8.6 | +2.9 | **+7.6** | 14/14 | .0001 (uncorrected) |
| central complex gap (precondition) | +5.0 | +1.1 | **+2.9** | 12/14 | .0006 (uncorrected) |
| P1 sensorimotor: shorter paths > 4% control | +6.5 | +1.7 | **+6.2** | 13/14 | .0007 |
| P2 central complex: shuffled weights > connectome | +3.3 | +0.5 | **+2.0** | 14/14 | .0005 |
| P3 sensorimotor: shorter paths > shuffled weights | +5.1 | +0.5 | **+4.0** | 13/14 | .0023 |
| P4 central complex: shuffled weights > shorter paths | +2.4 | +0.5 | **+1.7** | 13/14 | .0007 |

* Shorter paths close 78% of the sensorimotor gap (95% CI 67-88%; 500 and 1000 neurons).
* Shuffled weights close 67% of the central-complex gap (95% CI 54-84%).
* Pooled over experiments 11 and 12, all four tests have p <= .003 (Stouffer, uncorrected, not part of the verdict).

## Secondary (uncorrected)

* Moving many sensorimotor edges at constant path length gives +0.4 points over the connectome (p .27) and 6.5 fewer than the same dose with free length (0/14, p .0001). This is
  the other direction of the path-length test, and it agrees.
* Sensorimotor, 2000 neurons: a gap of 2.7 points; shorter paths beat their control by 1.1 (p .049). Weak, as in experiment 9.
* Central complex, weights shuffled only among each neuron's outputs: +0.9 points (p .09). The clear effect of this milder shuffle in experiment 10 is not confirmed.

## Limits

* Movements are executed, not imagined, and training and testing trials come from the same day. Cross-day motor imagery is what experiment 11 tested, without success.
* Decodability is the likely reason for the different outcomes, but the two data sets differ in more than that (task, days, laboratory), so this is not proven.
* The random graph (65-69%) is about level with CSP+LDA (68%). The results explain why one reservoir is worse than another, not how to beat a standard decoder.
* One connectome, one reservoir model.
