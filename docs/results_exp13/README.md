# Experiment 13: input/readout overlap and the sign of glutamate (BlueBEAR, 2026-12-22)

**The central complex claim is weaker than it looked; the sensorimotor claim is not affected.** By the rule fixed in advance, weight placement on the central
complex without input/readout overlap is **unclear**: it passes on High-Gamma and not on BCI IV 2a. With excitatory glutamate the central complex has no
clear deficit to explain.

Protocol, committed before any run: `docs/exp13_protocol.md`. All 114 tasks completed at the first attempt, and no accuracy was read before that. Raw runs:
`bluebear_results_exp13/` (72 files) and `bluebear_results_exp13_hgd/` (42). Reproduce:
`python scripts/analyze_exp13.py --bci bluebear_results_exp13 --hgd bluebear_results_exp13_hgd`. Full tables: `summary.md`.

## Primary: shuffled weights - connectome, disjoint input and readout (points)

| test | difference (95% CI) | subjects | p | p, Holm | with overlap |
|---|---|---|---|---|---|
| O1 BCI IV 2a | +1.0 (0.2 to 1.8) | 6/9 | .082 | .082 | +3.3 |
| O2 High-Gamma | +1.0 (0.5 to 1.5) | 11/14 | .004 | **.008** | +2.0 |

* The gap itself remains without overlap: +2.4 (9/9 subjects) and +2.1 (14/14), against +5.0 and +2.9 with it.
* Shuffling closes 42% (8-63%) and 48% (28-67%) of these smaller gaps. It does nothing at 500 neurons on either data set (p >= .57).
* Shuffled weights beat shorter paths on both (+1.0, p .04; +0.9, p .002; uncorrected).
* The effect has the same size on both data sets. The missed test on 9 subjects is no evidence that the effect is absent.

## Glutamate excitatory instead of inhibitory, BCI IV 2a (descriptive, uncorrected)

| region | contrast | glutamate inhibitory | glutamate excitatory |
|---|---|---|---|
| sensorimotor | random graph - connectome | +8.6 | +8.1, 9/9, p .004 |
| sensorimotor | shorter paths - control | +6.5 | +6.4, 9/9, p .004 |
| central complex | random graph - connectome | +5.0 | **+0.3, 5/9, p .57** |
| central complex | shuffled weights - connectome | +3.3 | +1.1, 8/9, p .008 |

* The central complex connectome keeps its accuracy (54.9 -> 55.0%); the random graph loses 4.5 points (59.9 -> 55.3%, 9/9 subjects). This comparison was not in the protocol.
* The share of the gap closed on the central complex is meaningless here (324% in `summary.md`), because the gap is close to zero.

## Limits

* The subjects were used before; this is not a replication.
* Excitatory glutamate was tested on one data set, and on the central complex only with overlapping input and readout.
* With excitatory glutamate the central complex connectome chose the smallest rho of the grid (0.2) in 44% of the runs. A lower value might help it a little, which would
  not restore the deficit.
