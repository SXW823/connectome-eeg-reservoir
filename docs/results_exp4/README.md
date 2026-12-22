# Experiment 4 (BlueBEAR, 2026-12-20/21)

Raw CSVs: branch `claude/project-thread-jvr4c2`, folder `bluebear_results_exp4/` (162 tasks, all completed).
Reproduce: `python scripts/analyze_exp4.py bluebear_results_exp4 docs/results_exp4`.
Setting as in step 3 (output-neuron readout, last 15% of trial, 9 subjects x 5 seeds), rho grid 0.2-3.2,
two normalisations (spectral radius; Frobenius ||W||_F/sqrt(n)), 3 regions x 500/1000/2000 neurons.

## Findings

1. **Normalisation does not explain the deficit.** Gaps change by < 1.5 points between the two norms on sensorimotor
   and central complex. The connectome is still significantly worse than degree-preserving and Erdos-Renyi nulls
   on central complex (all sizes, 0-1/9 wins, p_holm = 0.012) and sensorimotor (5/6 settings vs ER, 6/6 vs DP).
2. **Mushroom body ties** everywhere (no comparison significant after Holm).
3. **Sensorimotor gap shrinks with size**: about -10 points at 500, -5 to -6 at 1000, -3 at 2000.
4. **Weights don't matter, topology does.** The shuffled-weights null (same edges, permuted magnitudes) is never
   significantly different from the connectome on sensorimotor; rewiring the edges (degree-preserving) is what helps.
5. Grid edge: under radius norm the central-complex connectome still often picks rho = 3.2; under fro norm edge hits are
   <= 4% at the top (up to 24% at the bottom on mushroom_body_2000).

## Candidate mechanism (graph statistics, 1000-neuron subnets, seed 0)

| subnet | wiring | reciprocity | mean hops input->output |
|---|---|---|---|
| sensorimotor | connectome / shuffled | 0.33 | 3.66 |
| sensorimotor | degree-preserving / ER | 0.05 / 0.04 | 2.28 / 2.22 |
| mushroom body | connectome / shuffled | 0.41 | 2.41 |
| mushroom body | degree-preserving / ER | 0.06 / 0.03 | 2.29 / 2.34 |
| central complex | connectome / shuffled | 0.48 | 2.43 |
| central complex | degree-preserving / ER | 0.09 / 0.06 | 2.10 / 1.93 |

Connectomes have 5-10x more reciprocal edges than any null. The deficit tracks the extra input-to-output distance:
large on sensorimotor (+1.4 hops), none on mushroom body (+0.1 hops, tie). Next test: nulls that preserve
degree *and* reciprocity, to separate reciprocity from path length.

## Experiment 5: degree- and reciprocity-preserving null (2026-12-21)

Raw CSVs: same results branch, `bluebear_results_exp4/exp5_{radius,fro}/` (162 tasks, all completed). Only the new
wiring was run; other wirings are identical to experiment 4 (same seeds and grid) and are merged by the script.

**Reciprocity does not explain the deficit.** The `reciprocity_preserving` null keeps every neuron's degrees *and*
the connectome's 28-58% reciprocal pairs, yet it beats the connectome as clearly as the plain degree-preserving null:

| subnet | fro: conn - recip_pres | radius: conn - recip_pres |
|---|---|---|
| sensorimotor 500 / 1000 / 2000 | -10.4 / -6.6 / -2.2 | -10.0 / -5.5 / -2.6 (p_holm 0.08) |
| central complex 500 / 1000 / 2000 | -5.2 / -5.3 / -4.6 | -3.9 / -5.4 / -5.2 |
| mushroom body 500 / 1000 / 2000 | -1.1 / -0.1 / -1.1 (n.s.) | -1.0 / +0.6 / -0.5 (n.s.) |

Points of accuracy, paired over 9 subjects; 0-2/9 subjects favour the connectome on SM and CX, p_holm <= 0.035
except where marked. Combined with experiment 4: keeping the exact edges (shuffled weights) reproduces the
connectome's low accuracy; keeping degrees and reciprocity but moving the edges does not. So the cost lies in the
specific arrangement of edges beyond degree and reciprocity. Input-to-output distance is one such property
(sensorimotor: 3.6-3.8 hops vs 2.1-2.4 in every rewired null, see `graph_stats.csv`), but the central complex loses
5 points with only +0.3 hops, so distance is not the whole story either.
