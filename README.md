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
On BlueBEAR: `bash slurm/setup_bluebear.sh` once, set `--account` in `slurm/run_subject.sbatch`, then `bash slurm/submit_all.sh`.

## Layout

- `flyres/connectome.py` loads MaleCNS and extracts subnets (sensorimotor pathway, mushroom body, central complex)
- `flyres/nulls.py` null wirings
- `flyres/esn.py` leaky echo state network, spectral-radius normalisation, lesions
- `flyres/eeg.py` data loading, corruption, CSP, envelope features
- `flyres/decoder.py` reservoir decoder and per-wiring tuning
- `flyres/baselines.py` CSP+LDA, EEGNet
- `flyres/arm.py` MuJoCo reaching

## Data sources

- MaleCNS v1.0 connectome (Janelia / Google, Cell 2026): `gs://flyem-male-cns/v1.0/connectome-data/flat-connectome/`
- BCI Competition IV 2a (Graz), via MOABB `BNCI2014_001`
