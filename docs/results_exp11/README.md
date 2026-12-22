# Experiment 11: frozen replication on a second EEG data set (BlueBEAR, 2026-12-22)

**Neither mechanism claim replicated under the criteria fixed beforehand. The deficit itself did: the connectome again loses to the random
graph in both regions.** Decoding on the new data is close to chance for most subjects, which makes the test much weaker than planned.

Protocol, committed before any run: `docs/exp11_protocol.md`. Data: Zhou et al. 2021, 20 subjects, nobody excluded. Raw runs: `bluebear_results_exp11/` (120/120 tasks,
jobs 65318301-06, no reruns). Reproduce: `python scripts/analyze_exp11.py --runs bluebear_results_exp11`. Full tables: `summary.md`.

## Verdict (points; two-sided Wilcoxon over 20 subjects)

| test | original, 9 subjects | new data | subjects in the predicted direction | p | p, Holm |
|---|---|---|---|---|---|
| sensorimotor gap (precondition) | +8.6 | **+2.9** | 15/20 | .0013 | |
| central complex gap (precondition) | +5.0 | **+1.1** | 14/20 | .0061 | |
| P1 sensorimotor: shorter paths > 4% control | +6.5 | +1.7 | 10/20 | .11 | .42 |
| P2 central complex: shuffled weights > connectome | +3.3 | +0.5 | 11/20 | .45 | .87 |
| P3 sensorimotor: shorter paths > shuffled weights | +5.1 | +0.5 | 12/20 | .11 | .42 |
| P4 central complex: shuffled weights > shorter paths | +2.4 | +0.5 | 9/20 | .43 | .87 |

* Sensorimotor, path length: **not replicated**. Central complex, weight placement: **not replicated**.
* All four differences have the predicted sign. Shorter paths close 72% of the sensorimotor gap (95% CI 43-96%); shuffled weights close 43% of the
  central-complex gap (CI -11 to 65%, so compatible with nothing). These shares are descriptive and do not overturn the tests.

## Exploratory, done after the verdict was known (`scripts/exp11_floor.py`, `exploratory_floor.md`)

* CSP+LDA beats chance (.300 needed at 240 trials) in only 8 of 20 subjects. The random graph reaches 33% on sensorimotor, against 61% on BCI IV 2a.
  Where nothing can be decoded, no wiring can win.
* Transfer between days is part of the problem: cross-validated accuracy inside the training session is 44% (best grid point, so optimistic).
* The sensorimotor differences grow with decodability (P1 against CSP+LDA: Spearman .58, p .008; against training-session accuracy: .53, p .016).
  In the more decodable half P1 is +3.2 points (8/10, p .037 uncorrected), in the other half +0.2.
* The central-complex claim does not recover this way: +0.9 points (6/10, p .38) in the more decodable half, against +3.3 originally.

## What can be claimed now

* Supported on two data sets: the connectome loses to a degree-preserving random graph on sensorimotor and central-complex subnets.
* Sensorimotor path length: shown on one data set; the second is inconclusive and points the same way.
* Central-complex weight placement: shown on one data set; the second gives no support.

## Mistake in the planning

The power analysis (> 99%) assumed effects of the original size, or half of it. It did not consider that this data set might be near chance across days. A decodability check
on the training session, which reveals nothing about the wirings, should have been part of the protocol.
