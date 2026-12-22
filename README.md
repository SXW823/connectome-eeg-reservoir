# flyres: fly connectome reservoirs for EEG decoding and arm control

Does the wiring of a real fly brain help when it decodes human EEG? Studies so far found that a connectome-wired
reservoir matches random wiring on accuracy, but some report advantages in robustness (pruning, overfitting,
hyperparameter sensitivity) and wiring efficiency on synthetic tasks. This project tests whether those advantages
hold on real, noisy motor-imagery EEG, and uses the decoder to drive a simulated arm.

Main setting: EEG enters the network only through its sensory neurons, the readout sees only descending neurons,
and only the last 15% of each trial. The signal has to travel through the wiring and be remembered, so
the recurrent wiring matters (with no recurrence the readout is at chance).

```
EEG (BCI IV 2a, 22 ch) -> CSP sources -> mu/beta log-envelopes (25 Hz)
   -> fixed reservoir wired from the MaleCNS v1.0 connectome (sensory -> central -> descending neurons)
   -> ridge readout -> 4 classes -> MuJoCo 2-link arm reaches one of 4 targets
```

## Hypotheses (each compared with matched null wirings at equal spectral radius)

| | Claim | Measured by |
|---|---|---|
| H1 | Connectome wiring degrades more slowly when neurons are lesioned | accuracy vs. fraction pruned (random and by region) |
| H2 | ... and when the EEG is noisy, has dead channels, or comes from a new session | accuracy vs. SNR / dropped channels; cross-session |
| H3 | ... and is less sensitive to hyperparameters | spread of inner-CV accuracy over the tuning grid |
| H4 | ... and reaches the same accuracy with less wiring | edges and total absolute weight (wiring cost) |

## Wirings

All matched in neurons and edges; every wiring is tuned separately on the same grid (Liu 2026 shows that tuning only
on the real wiring biases the comparison).

- `connectome`: real MaleCNS synapse counts, signed by predicted transmitter (ACh +, GABA/Glu -)
- `degree_preserving`: directed edge swaps keeping each neuron's in/out degree and sign
- `shuffled_weights`: real edges, magnitudes permuted
- `erdos_renyi`: random edges, same magnitudes and inhibitory fraction
- `no_recurrence`: no recurrent weights (tests whether recurrence helps at all)
- Baselines: CSP+LDA and EEGNet-8,2

## Quick start

```bash
python -m venv ~/venvs/flyres && source ~/venvs/flyres/bin/activate
pip install -e ".[test]"
pytest -q                                   # 7 tests on synthetic data
scripts/download_connectome.sh data/malecns-v1.0
python scripts/extract_subnets.py --data-dir data/malecns-v1.0      # 9 subnets, ~30 s
python scripts/run_decoding.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --seeds 0 --arm --out results/s1.csv
```

The EEG data downloads automatically through MOABB on first use (about 1.6 GB for 9 subjects; set `MNE_DATA`).
On BlueBEAR (login node): `bash slurm/setup_bluebear.sh` once, then `ACCOUNT=<project-code> bash slurm/submit_all.sh`.

## Experiment 6: few-shot and cross-subject

Does the connectome help when labelled data are scarce? 6a trains on 5/10/20/40/72 trials per class from session 0
(20 paired resamples per size) and tests on session 1. 6b trains on the other eight subjects (Euclidean-aligned),
plus 0/5/10 target trials per class. No grid tuning on the few trials: each wiring borrows the most common
full-data choice of the other subjects from experiments 4/5 (`configs/exp6_tuned_fro.csv`).

```bash
python scripts/run_fewshot.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --out results/exp6/fewshot/sensorimotor_1000/s1.csv
python scripts/run_loso.py    --subjects 1 --subnet data/subnets/sensorimotor_1000 --out results/exp6/loso/sensorimotor_1000/s1.csv
ACCOUNT=<project-code> bash slurm/submit_exp6.sh       # BlueBEAR, 7 arrays x 9 subjects
python scripts/analyze_exp6.py results/exp6 docs/results_exp6
```

## Layout

- `flyres/connectome.py` loads MaleCNS and extracts subnets (sensorimotor pathway, mushroom body, central complex)
- `flyres/nulls.py` null wirings
- `flyres/esn.py` leaky echo state network, spectral-radius normalisation, lesions
- `flyres/eeg.py` data loading, corruption, CSP, envelope features
- `flyres/decoder.py` reservoir decoder and per-wiring tuning
- `flyres/baselines.py` CSP+LDA, EEGNet
- `flyres/fewshot.py` few-shot draws, borrowed hyperparameters, Euclidean alignment (experiment 6)
- `flyres/arm.py` MuJoCo reaching

## Experiment 8: causal test of the dense core

`flyres/nulls.py` rewires only the connectome's dense core (`leading_core`: top 10% of neurons on the leading eigenvector) or only
everything else: `core_shuffled`, `core_dissolved`, `core_dissolved_x5`, `core_removed`, `core_kept`, and the dose controls
`sham_rewired` / `sham_rewired_x5`. Submit with `slurm/submit_exp8.sh`, analyse with `scripts/analyze_exp8.py` (its docstring lists the
contrasts, fixed before the full run); graph effects of each manipulation: `docs/results_exp8/core_graph_stats.csv`.

Result: the core is not the cause (`docs/results_exp8/README.md`).

## Experiment 9: is path length the cause?

`hops_short` moves 4% of the edges to shorten the input -> readout paths; `hops_fixed` rewires 17-64% of them at (nearly) constant path
length; `hops_short_sham` and `hops_free` are the matched dose controls. Submit with `slurm/submit_exp9.sh`, analyse with
`scripts/analyze_exp9.py` (contrasts in its docstring); what each wiring does to the graph: `docs/results_exp9/hop_graph_stats.csv`.

Result: path length explains most of the gap on the 500- and 1000-neuron sensorimotor subnets, but not at 2000 neurons and not on
the central complex (`docs/results_exp9/README.md`).

## Experiment 10: what is left of the gap

Same edges with the weights shuffled per source (`weights_pre`), per target (`weights_post`) or made equal (`flat`,
`degree_preserving_flat`), 4% of the edges turned into direct input -> readout synapses (`direct_short`), and shorter paths plus shuffled
weights (`hops_short_shuffled`). `slurm/submit_exp10.sh`, `scripts/analyze_exp10.py`.

Result: weight placement is the main factor on the central complex (`docs/results_exp10/README.md`). Overall conclusions of experiments
7-10: `docs/mechanism_summary.md`.

## Experiment 11: frozen replication

The two main findings are tested on a second data set (Zhou et al. 2021, 20 subjects) with tests, thresholds and settings fixed beforehand:
`docs/exp11_protocol.md`. Data: `scripts/prepare_zhou2020.py`; runs: `slurm/submit_exp11.sh`; verdict: `scripts/analyze_exp11.py`.

Result: the deficit replicated in both regions, the two explanations did not. Most subjects of this data set decode near chance
(`docs/results_exp11/README.md`).

## Experiment 12: second frozen replication

The same tests on the High-Gamma Dataset with a decodability gate fixed beforehand: `docs/exp12_protocol.md`. Data: `scripts/prepare_highgamma.py`;
runs: `slurm/submit_exp12.sh`; verdict: `scripts/analyze_exp12.py`.

Result: both explanations replicated on this data set (`docs/results_exp12/README.md`). Experiments 11 and 12 are always reported together.

## Data sources

- MaleCNS v1.0 connectome (Janelia / Google, Cell 2026): `gs://flyem-male-cns/v1.0/connectome-data/flat-connectome/`
- BCI Competition IV 2a (Graz), via MOABB `BNCI2014_001`
- Zhou et al. 2021, seven-session motor imagery (Zenodo 18988317, CC-BY 4.0)
- High-Gamma Dataset, Schirrmeister et al. 2017 (GIN robintibor/high-gamma-dataset, CC-BY 4.0)
