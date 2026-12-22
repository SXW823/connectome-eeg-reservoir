# Why the fly connectome loses to random graphs as an EEG reservoir (experiments 7-11)

**Replication status (experiment 11):** on a second data set with 20 subjects and frozen tests, the deficit itself replicated in both regions, but
neither cause below did. Most of those subjects decode near chance, so the test was weak. In the exploratory follow-up the path-length effect
shows up in the decodable subjects and the weight-placement effect does not. Read the table below as results on one data set.

Setting: MaleCNS subnets as fixed tanh echo state reservoirs, BCI IV 2a four-class motor imagery, 9 subjects, linear readout from the
output neurons at the end of the trial, every wiring tuned with the same grid. The reference is the degree-preserving random graph.

| subnet family | gap to the random graph | main cause found | share it explains |
|---|---|---|---|
| sensorimotor, 500 / 1000 neurons | 11.0 / 6.2 points | long input -> readout paths (3.7 synapses against 2.1-2.3) | 85% / 72% |
| sensorimotor, 2000 neurons | 2.9 points | none found | path length: none; paths and weights together: 44%, not significant |
| central complex, 500 / 1000 / 2000 | 4.5 / 6.1 / 4.4 points | strong synapses sit on particular partners | 57% / 54% / 93% |
| mushroom body | 1.0-1.2 points, not significant | no gap to explain | |

## What was ruled out

* **The dense reciprocal core** (exp 8). It correlated with the gap in exp 7, but keeping it and rewiring the rest closes 79-92% of the
  gap, and dissolving it does no better than a size-matched control.
* **A large spectral radius relative to the total weight** (exp 8): the core-kept graphs have the same one and decode almost as well as
  random graphs.
* **Reciprocity and degree sequence** (exp 5), **normalisation** (exp 4), **short memory** (exp 7).
* **Missing direct input -> readout synapses** as a separate factor (exp 10).

## How the evidence was built

Each candidate was tested by an intervention on the graph with a dose control: the same number of moved edges without the change of
interest. Contrasts were written down before each full run. Path length has both directions: shortening paths with 4% of the edges
helps, and moving 32-49% of the edges at constant length does not (sensorimotor 500 and 1000).

## Limits

* The causes were found on one EEG data set with 9 subjects, reused in experiments 4-10, and one connectome. The frozen test on a second data
  set did not confirm them (`docs/results_exp11/README.md`).
* The smallest possible p with 9 subjects is .0039, so significance says little about effect size.
* Shares are ratios of means and are uncertain where the gap is small (sensorimotor 2000).
* About 1-2 points of the gap remain unexplained in both regions.
* All of this concerns decoding with a fixed reservoir and a linear readout. It does not say the wiring is poor for what the fly uses it for.

Details: `docs/results_exp7/`, `docs/results_exp8/`, `docs/results_exp9/`, `docs/results_exp10/`, `docs/results_exp11/`.
