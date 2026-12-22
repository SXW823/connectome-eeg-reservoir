# Experiment 7: mechanism of the connectome-vs-null gap (BlueBEAR, 2026-12-21)

> **Update (experiment 8):** the causal test does not support the dense-core explanation in section 3. Keeping the core and rewiring
> the rest recovers 79-92% of the gap. See `docs/results_exp8/README.md`.

Raw CSVs and logs: `bluebear_results_exp7/` (234/234 tasks, jobs 65278233-60, no failures). Graph statistics were
computed in the cloud (`graph_mechanism.csv`, 18 subnets x 3 seeds). Reproduce:
`python scripts/analyze_exp7.py --exp45 <exp4/5 raw CSVs> --exp7 bluebear_results_exp7 --out docs/results_exp7`.
Everything is fro norm, exp4 rho grid, 9 subjects x 5 seeds (dynamics: 3 seeds), output-neuron readout, last 15% of trial.

## 1. Input/readout overlap does NOT explain the mushroom body tie or its frozen-readout robustness

*Corrected 2026-12-21: an earlier version called both a selection artefact. The disjoint control below contradicts that.*

* In the original MB subnets 76% / 93% / 52% (500/1000/2000) of readout neurons also receive EEG directly (CX 44/48/28%,
  SM 0%). This does explain why no-recurrence scores 0.50 on MB/CX and 0.25 on SM.
* **The tie survives disjoint I/O.** `mushroom_body_dio_*` reaches 0.58-0.59 and still ties every null (|diff| <= 0.9 points,
  all p_holm >= 0.12).
* **The frozen-readout robustness survives too.** Silencing all non-I/O KCs, drop for connectome vs degree-preserving:
  3.4 vs 7.3 points (mushroom_body_1000, 7/9 subjects, p = 0.020), 3.3 vs 14.4 (2000, 8/9, p = 0.008), and with disjoint I/O
  4.6 vs 12.5 (mushroom_body_dio_1000, 8/9, p = 0.008). No advantage at 500 (3.1 vs 3.4). p uncorrected; lesions with
  disjoint I/O were run at 1000 only.
* With a retrained readout, losing all non-I/O KCs costs 0-0.4 points in the connectome and 0.4-1.5 in the null, so these KCs
  are not needed for the achievable accuracy in either wiring. Why the connectome's trained readout depends less on them
  is open.

## 2. A real PN -> KC -> MBON + APL circuit does not rescue the connectome either

* mb_circuit (ALPN input, ~5 PN claws per KC, APL feedback, MBON readout): connectome 0.58 ties degree-preserving and ER
  (0 to -1.2 points); reciprocity-preserving is better by 1.8 points at 1000/2000 (p_holm 0.02-0.11).
* Random PN->KC wiring (claw counts kept) = connectome (-0.2 to -0.6 points, n.s.): the specific PN->KC map does not matter.
* Removing APL changes accuracy by about 1 point; 10% k-WTA on KCs **hurts** every wiring by 1-4 points, and the connectome
  most (-4.3 points vs no k-WTA, p_holm 0.016-0.047), so idealised sparse coding is not an advantage here.
* In this circuit the KCs are necessary: lesioning all of them costs the connectome 13.6 points after retraining
  (degree-preserving: 3.0, because the rewired null has direct PN -> MBON edges).

## 3. Why the connectome loses on SM and CX: a dense reciprocal core that monopolises the gain

Static and dynamic statistics against the connectome-minus-null accuracy gap (Spearman; 9 subnets x 4 nulls for the
dynamics rows, x 3 nulls for direct synapses and hops; points are not independent, so treat p as descriptive):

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
  experiments 4-5. On CX, however, shuffling the magnitudes beats the connectome by 2.6-4.1 points, so weights matter there.
* Memory is not the bottleneck: memory capacity is small in every wiring (1-5 steps) and the CX connectome even has more of it
  (4.9-5.1 vs 1.2-3.2) while losing 2-6 points.
* Disjoint I/O halves the CX gap (-5 -> -2.4 to -2.8 points, still p_holm 0.016 at 1000/2000).

Interpretation: the strongest recurrent loops of the connectome sit in a small, dense, mostly reciprocal core. The core sets the
spectral radius, so rescaling to a useful radius leaves the rest of the network weakly coupled and the readout sees a
low-dimensional signal. On SM this is compounded by the input -> readout bottleneck (almost no readout neuron gets direct input,
input -> readout transfer rank 3-11 vs 30-160 in the nulls). This is correlational; a causal test is to rewire only the core.
