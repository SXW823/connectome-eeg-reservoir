# Experiment 7: mechanism of the connectome-vs-null gap (BlueBEAR, 2026-12-21)

Raw CSVs and logs: `bluebear_results_exp7/` (234/234 tasks, jobs 65278233-60, no failures). Graph statistics were
computed in the cloud (`graph_mechanism.csv`, 18 subnets x 3 seeds). Reproduce:
`python scripts/analyze_exp7.py --exp45 <exp4/5 raw CSVs> --exp7 bluebear_results_exp7 --out docs/results_exp7`.
Everything is fro norm, exp4 rho grid, 9 subjects x 5 seeds (dynamics: 3 seeds), output-neuron readout, last 15% of trial.

## 1. The mushroom body "advantage" was an input/readout selection artefact

* In the original MB subnets 76-93% of readout neurons (mostly MBONs/DANs) also receive EEG directly (CX 28-48%, SM 0%).
  That is why no-recurrence scores 0.50 on MB/CX and 0.25 on SM.
* Lesioning **all** non-I/O Kenyon cells (837 of 1000 neurons) in mushroom_body_1000 costs 3.4 points with a frozen readout
  and 0.1 points after retraining. The decoder does not use the KCs, so pruning them cannot hurt: the "pruning robustness"
  is robustness of neurons that carry no signal. Same at 500 and 2000.
* With disjoint input and readout (`mushroom_body_dio_*`), MB accuracy rises to 0.58-0.59 and still ties every null
  (|diff| <= 0.9 points, all p_holm >= 0.12). Even there, removing all non-input KCs costs only 0.4 points after retraining.

## 2. A real PN -> KC -> MBON + APL circuit does not rescue the connectome either

* mb_circuit (ALPN input, ~5 PN claws per KC, APL feedback, MBON readout): connectome 0.58 ties degree-preserving and ER
  (0 to -1.2 points); reciprocity-preserving is better by 1.8 points at 1000/2000 (p_holm 0.02-0.11).
* Random PN->KC wiring (claw counts kept) = connectome (-0.2 to -0.6 points, n.s.): the specific PN->KC map does not matter.
* Removing APL changes accuracy by about 1 point; 10% k-WTA on KCs **hurts** every wiring by 1-4 points, and the connectome
  most (-4.3 points vs no k-WTA, p_holm 0.016-0.047), so idealised sparse coding is not an advantage here.
* In this circuit the KCs are necessary: lesioning all of them costs the connectome 13.6 points after retraining
  (degree-preserving: 3.0, because the rewired null has direct PN -> MBON edges).

## 3. Why the connectome loses on SM and CX: a dense reciprocal core that monopolises the gain

Static and dynamic statistics against the connectome-minus-null accuracy gap (Spearman over 9 subnets x 4 nulls; points are
not independent, so treat p as descriptive):

| statistic (connectome minus null) | Spearman with gap |
|---|---|
| density of the top-10% core of the leading eigenvector, relative to the subnet | -0.79 |
| mean spread (1/IPR/n) of the 10 leading eigenvectors | +0.70 |
| direct input -> readout synapses (fraction of readout neurons with one) | +0.71 |
| mean input -> readout hops | -0.70 |
| effective spectral radius chosen by tuning | -0.67 |
| participation ratio of readout-neuron states / n_out | +0.60 |
| linear memory capacity (readout) | +0.04 (no relation) |

* Sensorimotor connectome: the leading eigenvector puts 99.6-99.9% of its mass on 10% of neurons, whose edges are 77-89%
  reciprocal and 7-8x denser than the subnet (degree-preserving: 68% of mass, 8-12% reciprocal, 2x). After the matrix is
  scaled, only 19-23% of neurons are active (nulls 64-96%), readout states have participation ratio 1.9-2.6 vs 4.9-8.1.
* The same holds in CX (core density 5-11x, 64-69% neurons active vs 95-99%) and less so in MB, where the gap is zero.
* The shuffled-weights null (same edges) reproduces the core and the low dimensionality and also loses on SM, consistent with
  experiments 4-5 (edges matter, magnitudes do not).
* Memory is not the bottleneck: memory capacity is small in every wiring (1-5 steps) and the CX connectome even has more of it
  (4.9-5.1 vs 1.2-3.2) while losing 2-6 points.
* Disjoint I/O halves the CX gap (-5 -> -2.4 to -2.8 points, still p_holm 0.016 at 1000/2000).

Interpretation: the strongest recurrent loops of the connectome sit in a small, dense, mostly reciprocal core. The core sets the
spectral radius, so rescaling to a useful radius leaves the rest of the network weakly coupled and the readout sees a
low-dimensional signal. On SM this is compounded by the input -> readout bottleneck (almost no readout neuron gets direct input,
input -> readout transfer rank 3-10 vs 40-150 in the nulls). This is correlational; a causal test is to rewire only the core.
