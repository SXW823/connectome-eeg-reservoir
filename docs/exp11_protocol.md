# Experiment 11 protocol: frozen replication on a second EEG data set

Written and committed before any decoding run on the new data. The git history is the time stamp.

## Claims under test

1. **Sensorimotor subnets (500, 1000 neurons):** the connectome loses to the random graph because its input -> readout paths are long.
2. **Central complex subnets (500, 1000, 2000 neurons):** it loses because of where the strong synapses sit.

## Data

Zhou et al. 2021 (doi 10.3389/fnhum.2021.701091, Zenodo record 18988317, CC-BY 4.0): 20 healthy subjects, imagery of left hand, right hand and
feet, plus rest; 26 or 41 EEG channels; seven sessions of about 240 trials. Different laboratory, amplifier, subjects and fourth class
(rest instead of tongue) from BCI IV 2a. Chosen because it is a four-class, multi-session public set with about as many trials per
session, so the original design (train on session 1, test on session 2) carries over. Chosen from data set descriptions only.

Used: the first two sessions. Processing as in experiments 4-10: 4-40 Hz, 0.5-3.5 s after the cue, 250 Hz, eight CSP components, mu and beta
envelopes, final-window readout from the output neurons.

## Frozen settings

Same subnets, wirings, wiring seeds (0-4), fro norm, hyperparameter grid and inner cross-validation as experiments 4, 9 and 10. Nothing is tuned on
the new data beyond the per-subject cross-validation on the training session that every wiring gets. Runs: `slurm/submit_exp11.sh`.

## Tests (`scripts/analyze_exp11.py`)

Unit: subject, averaged over the five seeds and the subnet sizes named in each claim. Two-sided Wilcoxon signed-rank test; a test holds if the
difference has the predicted sign and p < .05.

* **Precondition per region:** all rewired - connectome > 0 (uncorrected). If it fails, the claim is *not testable* and the deficit itself did not
  replicate.
* **P1** sensorimotor: shorter paths (4% of edges moved) - same dose at constant length > 0
* **P2** central complex: weights shuffled on the same edges - connectome > 0
* **P3** sensorimotor: shorter paths - weights shuffled > 0
* **P4** central complex: weights shuffled - shorter paths > 0

P1-P4 are Holm-corrected together. Claim 1 is **replicated** if P1 and P3 hold, claim 2 if P2 and P4 hold; **partly replicated** if only P1 (or P2) holds;
otherwise **not replicated**. P3 and P4 carry the "sensorimotor: paths, central complex: weights" part of the claim.

Secondary results (shares of the gap, `hops_fixed`, `hops_free`, `weights_pre`, sensorimotor 2000, CSP+LDA) are reported but do not change the verdict.

## Rules

* The verdict is reported whatever it is. No other data set replaces this one if it fails.
* All 20 subjects are analysed. A subject is dropped only if the files cannot be read or a class has fewer than 20 trials in a session, before
  any accuracy is computed, and this is reported.
* Failed jobs are rerun with the same settings. No accuracy is looked at before all runs are complete.

## Power

With the effect sizes of the original nine subjects, 20 subjects give > 99% power for each test at alpha .0125. With effects half as large it is 95% (P1), 99%
(P2), 51% (P3) and 94% (P4). P3 is the weak point: "partly replicated" for claim 1 could be a lack of power.
Checked on the original runs, the script returns *replicated* for both claims, as it must.

## Clarifications after the data check, before any accuracy was computed or seen (2026-12-22)

* **Time window.** The class marker in this data set usually comes about 1 s after the cue, at imagery onset. The frozen code cuts 0.5-3.5 s after the
  marker, so "after the cue" above should read "after the class marker" (about 1.5-4.5 s after the cue). This stays inside the 5 s imagery period
  and is what MOABB does for this data set. The code is unchanged and nothing is rerun.
* **Sessions.** The folders used are `session_1` and `session_2` for every subject. The files carry no recording dates, so the order rests on these names.
* **Trials.** All 20 subjects pass: 240 trials per session (60 per class), except subject 10 (238 in session 1) and subject 17 (295 in one session).
  No flat channels. Nobody is excluded.
* Runs: jobs 65318301-06, submitted once from commit e01e645.
