# Experiment 9: is input -> readout path length the cause of the deficit? (BlueBEAR, 2026-12-22)

**On the smaller sensorimotor subnets, largely yes. At 2000 sensorimotor neurons and on the central complex, no.** At 500 and 1000
sensorimotor neurons, moving 4% of the edges so that paths get shorter closes 85% and 72% of the gap to the random graph. Moving 32-49%
of the edges without shortening the paths closes 8% and 17% (not significant).

Raw data: `bluebear_results_exp9/` (108/108 tasks, jobs 65293174-86). fro norm, exp4 rho grid, 9 subjects x 5 seeds; connectome and
all-rewired (degree-preserving) reference from exp4. Contrasts were fixed in `scripts/analyze_exp9.py` before the full run.
Reproduce: `python scripts/analyze_exp9.py --exp9 bluebear_results_exp9`.

![Accuracy against path length](path_length.png)

## Accuracy minus connectome (points; Holm p over the six subnets)

| subnet | all rewired (gap) | 4% moved, paths shortened | 4% moved, same length | many moved, same length | equally many moved, length free |
|---|---|---|---|---|---|
| sensorimotor 500 | +11.0 (.023) | **+9.3** (.023) | +0.3 (.87) | +0.9 (.75) | +9.6 (.023) |
| sensorimotor 1000 | +6.2 (.023) | **+4.5** (.031) | +0.6 (.99) | +1.0 (.75) | +5.0 (.023) |
| sensorimotor 2000 | +2.9 (.023) | -0.3 (1.0) | -0.6 (.51) | -0.3 (.75) | +1.2 (.074) |
| central complex 500 | +4.5 (.023) | +1.9 (.023) | +1.0 (.023) | +1.6 (.14) | +2.1 (.023) |
| central complex 1000 | +6.1 (.023) | +0.5 (.61) | +0.6 (.59) | +2.2 (.047) | +2.3 (.023) |
| central complex 2000 | +4.4 (.023) | +0.3 (1.0) | -0.3 (.99) | +0.9 (.70) | +2.7 (.023) |

Averaged over sizes, shortened minus its 4% control is +4.4 on sensorimotor (9/9 subjects, p .008) and +0.5 on the central complex
(7/9, p .039). Same length minus length free, at equal numbers of moved edges, is -4.7 (0/9 subjects, p .008) and -0.8 (2/9, p .027).

## What this says

* **Sensorimotor, 500 and 1000 neurons:** path length is the main cause. The connectome needs 3.7 synapses from input to readout, the
  random graph 2.1-2.3; a targeted 4% change brings it to 2.6.
* **A remainder of about 2 points is not explained by path length** (paths shortened minus all rewired: -2.2, 0/9 subjects, p .008).
* **Sensorimotor, 2000 neurons:** shortening the paths equally well (3.6 -> 2.7) does nothing. The gap is also smallest here.
* **Central complex:** path length explains little. Accuracy rises with the number of moved edges, whichever way they are moved.

## Limits

* Shortening paths also changes which neurons drive the readout; mean path length is a summary of that change.
* On the central complex `hops_fixed` still shortens paths (2.43 -> 2.33 at 1000 neurons), so the two factors separate less well.
* None of these wirings changes the number of direct input -> readout synapses, which is far higher in the all-rewired
  sensorimotor graph (90% of readout neurons have one, against 0-10%). That was a candidate for the remainder;
  experiment 10 ruled it out.
