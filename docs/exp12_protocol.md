# Experiment 12 protocol: second frozen replication, on a data set that can be decoded

Written and committed before any download or run. The git history is the time stamp. Not started until the author approves the download and the submission.

## Why, and how it relates to experiment 11

Experiment 11 did not replicate either mechanism claim, on a data set where only 8 of 20 subjects could be decoded with CSP+LDA. That verdict stands. This
experiment does not replace it; both are always reported together, whatever comes out here. The new element is a decodability gate that is fixed in
advance and blind to the wirings. There is no third attempt with the same claims after this one.

## Claims under test (unchanged)

1. **Sensorimotor subnets (500, 1000 neurons):** the connectome loses to the random graph because its input -> readout paths are long.
2. **Central complex subnets (500, 1000, 2000 neurons):** it loses because of where the strong synapses sit.

## Data

High-Gamma Dataset (Schirrmeister et al. 2017, doi 10.1002/hbm.23730, GIN robintibor/high-gamma-dataset, CC-BY 4.0): 14 healthy subjects, left hand, right
hand, feet and rest, 128 EEG channels. Published four-class accuracy with FBCSP is 91%, with wider bands and more training trials than here. Chosen for that
reason, from published descriptions only.

Differences from BCI IV 2a that limit what a positive result means:

* movements are **executed**, not imagined;
* training and testing trials come from **the same day**.

Used: the training recording of each subject. Its trials are ordered in time; the first min(288, n/2) are for training and the last as many for
testing. 288 is the number of trials per session in BCI IV 2a, so the amount of training data is the same. The separate test recording is not used, because its authors
report lost sensors for subject 14. Channels: the 44 motor-cortex sensors chosen by the authors of the data set. No trial rejection. The rest as in experiments 4-11: 4-40 Hz,
0.5-3.5 s after the cue, 250 Hz, eight CSP components, mu and beta envelopes, final-window readout from the output neurons.

## Decodability gate

CSP+LDA, 5-fold cross-validation **inside the training part**. A subject is included if the accuracy is between 0.40 and 0.95: below, no wiring has anything to
decode; above, differences are squeezed at the ceiling. The gate uses no reservoir and no test trial. It is computed once by
`scripts/prepare_highgamma.py --gate configs/exp12_gate.csv` and committed before the runs are submitted. All 14 subjects are run in any case. With fewer than 9 included subjects the result is
*not testable*.

## Frozen settings

Same subnets, wirings, wiring seeds (0-4), fro norm, hyperparameter grid and inner cross-validation as experiment 11. Runs: `slurm/submit_exp12.sh` (6 arrays x 14 subjects, 84 tasks).

## Tests (`scripts/analyze_exp12.py`)

Precondition, P1-P4, Holm correction and the rule for *replicated / partly replicated / not replicated / not testable* are imported from `scripts/analyze_exp11.py` without
change. See `docs/exp11_protocol.md`.

Reported, but not part of the verdict: the same tests without the gate; a pooled test over experiments 11 and 12 (Stouffer, weights sqrt(n), all
20 subjects of experiment 11); the secondary contrasts and shares of experiment 11.

## Rules

* The verdict is reported whatever it is.
* Besides the gate, a subject is dropped only if the file cannot be read or a class has fewer than 20 trials in a part, before any accuracy is computed.
* Failed jobs are rerun with the same settings. No reservoir accuracy is looked at before all runs are complete.
* If the check of the files forces a change to the loader, it is made and committed before the gate is computed.

## Power (simulated from the nine original subjects, Holm over four)

| subjects | effect | P1 | P2 | P3 | P4 | claim 1 | claim 2 |
|---|---|---|---|---|---|---|---|
| 14 | original | > .99 | > .99 | .99 | > .99 | .99 | > .99 |
| 14 | half | .88 | .93 | .51 | .87 | .51 | .87 |
| 9 | original | > .99 | > .99 | .84 | .99 | .84 | .99 |
| 9 | half | .54 | .60 | .23 | .48 | .23 | .46 |

These assume the noise of the original data. As in experiment 11, P3 is the weak point.
