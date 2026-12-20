# BlueBEAR batch, 2026-12-20

Raw CSVs: branch `results/bluebear-20261220`, folder `bluebear_results/`. Reproduce this folder with
`python scripts/analyze_results.py bluebear_results docs/results_20261220` on that branch.
Setting: 1000-neuron subnets, readout from output neurons over the last 15% of each trial, 9 subjects x 5 seeds,
each wiring tuned separately on the same grid. Statistics: seed-averaged per subject, paired Wilcoxon over 9 subjects,
Holm-corrected.

## Findings

1. **Accuracy.** Connectome wiring is worse than every null on the sensorimotor (-6.7 to -7.0 points vs.
   degree-preserving / Erdos-Renyi, 0/9 subjects better, p_holm = 0.012) and central-complex subnets (-8.5 to -9.8).
   On the mushroom body it ties (within 2 points). Best reservoirs (~0.61) match CSP+LDA and EEGNet (0.61).
2. **H1 lesions.** Sensorimotor and central-complex connectomes degrade faster than nulls (frozen and retrained readout).
   The mushroom-body connectome is the one positive case: with a frozen readout it degrades less than all nulls (9/9 subjects).
3. **H2 noise.** No advantage in absolute accuracy; under EEG-like noise all wirings converge (0.31-0.32 at 0 dB).
   A higher *fraction* retained by the connectome only reflects its lower clean accuracy.
4. **H3 sensitivity.** Lower spread over the tuning grid, but confounded with the lower peak accuracy.
5. **H4 wiring cost.** At equal spectral radius the connectome needs 2-6x less total absolute weight (9/9 subjects,
   all subnets), matching McAllister et al. 2026, but here it does not reach the same accuracy.

## Caveats before writing it up

- The connectome often picked the top of the spectral-radius grid (rho = 1.6 in about half of runs): extend the grid.
- Only 1000-neuron subnets; 500 and 2000 are extracted but not run.
- No-recurrence is at chance on the sensorimotor subnet by construction (readout neurons get no direct input).
