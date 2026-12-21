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
