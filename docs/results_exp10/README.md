# Experiment 10: what is left of the gap after path length? (BlueBEAR, 2026-12-22)

**Weight placement is the largest single factor found on the central complex: shuffling the weights over the same edges closes 66% of
the gap. Direct input -> readout synapses add nothing beyond shorter paths. Shorter paths plus shuffled weights close 82% of the
sensorimotor gap and 64% of the central-complex gap.** A small gap remains in both regions.

Raw data: `bluebear_results_exp10/` (54/54 tasks, jobs 65298687-93). fro norm, exp4 rho grid, 9 subjects x 5 seeds. connectome, all-rewired
and all-weights-shuffled runs come from exp4, shorter paths from exp9. Contrasts were fixed in `scripts/analyze_exp10.py` before the run;
the shuffled-weights result itself was already known from exp4. Reproduce:
`python scripts/analyze_exp10.py --exp10 bluebear_results_exp10`.

![Accuracy minus connectome](remaining_gap.png)

## Accuracy minus connectome (points, mean over 500/1000/2000 neurons, Holm over the two regions)

| change | sensorimotor | share of gap | central complex | share of gap |
|---|---|---|---|---|
| all rewired (the gap) | +6.7 (p .008) | 100% | +5.0 (.008) | 100% |
| all weights shuffled, same edges | +1.6 (.020) | 23% | **+3.3** (.008) | **66%** |
| shuffled among each neuron's outputs | +2.1 (.008) | 31% | +2.4 (.008) | 48% |
| shuffled among each neuron's inputs | +2.2 (.008) | 32% | +2.2 (.008) | 45% |
| all weights equal, same edges | +0.8 (.074) | 12% | +1.4 (.008) | 28% |
| 4% moved: shorter paths (exp9) | **+4.5** (.008) | **68%** | +0.9 (.008) | 18% |
| 4% moved: direct input -> readout synapses | +4.2 (.008) | 63% | +0.5 (.25) | 10% |
| shorter paths + weights shuffled | **+5.4** (.008) | **82%** | +3.2 (.008) | 64% |

## What this says

* **Central complex: which edges carry the strong synapses matters.** Permuting magnitudes within each neuron's outputs or inputs, which
  keeps its total output or input strength, already closes almost half the gap. So it is the pairing of strong synapses with particular
  partners, not only strong neurons.
* **Equal weights are not a cure.** With all magnitudes equal, a gap of 3.9 (central complex) and 5.5 (sensorimotor) remains, so topology
  alone also costs accuracy. Randomly placed unequal weights do better than equal ones on the same edges.
* **Direct synapses are not the missing piece.** They work about as well as shorter indirect paths on 500 and 1000 sensorimotor neurons
  and leave the same remainder (-2.5 against all rewired, p .008). Experiment 9 had named them as a candidate; that is ruled out.
* **Path length and weight placement partly add up on sensorimotor** (+0.9 from shuffling on top of shorter paths, p .020), but a
  remainder of 1.2 points (0/9 subjects, p .008) stays. On the central complex 1.8 points remain (p .008).
* **Sensorimotor, 2000 neurons:** no single change is significant on its own; both together give +1.2 of 2.9 points (p .074).
