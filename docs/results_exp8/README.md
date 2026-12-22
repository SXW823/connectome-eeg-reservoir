# Experiment 8: is the dense core the cause of the connectome's deficit? (BlueBEAR, 2026-12-22)

**No.** Keeping the core and rewiring everything else recovers 79-92% of the gap to the random graph. Removing the core's excess
density gains no more than a size-matched rewiring elsewhere. Experiment 7's correlation with core density was not causal.

Raw data: `bluebear_results_exp8/` (216/216 tasks, jobs 65284261-86). fro norm, exp4 rho grid, 9 subjects x 5 seeds. The 540 repeated
connectome runs are identical to exp4/exp7, so the all-rewired (degree-preserving) reference is taken from there. The contrasts were
fixed in `scripts/analyze_exp8.py` before the full run. Reproduce:
`python scripts/analyze_exp8.py --exp8 bluebear_results_exp8`.

![Accuracy difference to the connectome](core_test.png)

## Main contrasts (accuracy points, mean over 500/1000/2000 neurons, Holm over the three regions)

| question | contrast | sensorimotor | central complex | CX, separate input/readout |
|---|---|---|---|---|
| gap to explain | all rewired - connectome | +6.7 (p .012) | +5.0 (.012) | +2.4 (.012) |
| rewire only outside the core | core kept - connectome | **+6.0** (.012) | **+4.6** (.012) | **+1.9** (.012) |
| share of the gap closed | | 90% | 92% | 79% |
| is the core alone enough to hurt? | core kept - all rewired | -0.6 (.016) | -0.4 (.13) | -0.5 (.012) |
| does dissolving the core help? | core dissolved - sham | +0.5 (.53) | +0.4 (.53) | +0.3 (.53) |
| dissolving five successive cores | 5 cores - sham | +1.2 (.039) | +1.0 (.035) | +0.7 (.098) |
| deleting the core's synapses | core deleted - connectome | +0.1 (1.0) | +0.2 (1.0) | -0.1 (1.0) |

With 9 subjects the smallest possible p is .0039 (.012 after Holm). No single-core necessity contrast is significant in any of the 9 subnets.

## What this says

* **The core contributes at most about one point.** The residual of core kept (-0.4 to -0.6) and the five-core effect (+0.7 to +1.2)
  are small next to gaps of 2.4 to 6.7.
* **Gain monopolisation is not the explanation either.** `core_kept` has the same large spectral radius relative to the fro norm as the
  connectome (3.5-7.5, null about 1.2) and still decodes almost as well as the null.
* **Sensorimotor: a small rewiring anywhere outside the core is enough.** The sham moves 13-14% of the edges, leaves the core and all
  direct input -> readout synapses alone, and closes 72% of the gap (+4.8, p .012; +9.2 at 500 neurons, +1.0 and not significant at
  2000). It shortens the input -> readout path (3.8 -> 2.8, 3.7 -> 2.9, 3.6 -> 3.1 hops), while the fraction of active neurons and the
  readout's dimensionality barely change. So low-dimensional states are not the cause here; long paths fit, but were not isolated.
* **Central complex: the cost is spread over the network.** The sham does little (+0.6, n.s.) and paths are already short (2.4 hops).
  Only rewiring most of the edges outside the core closes the gap.

## Limits

* "Outside the core" includes the core's connections to the rest, so `core_kept` changes how the core is embedded.
* The core is the top 10% of neurons on the leading eigenvector, as in experiment 7; other definitions were not tested.
* The sham changes path length as a side effect. A test of path length needs rewiring that holds hops fixed.
* The mushroom body was run only as a no-gap control, without the dissolve and sham wirings (its core consists mostly of input and
  readout neurons). None of its contrasts is Holm-corrected.
