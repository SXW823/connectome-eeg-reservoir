# Experiment 6 cloud pilot (2026-12-21)

Subjects 1 and 3 only, so the confidence intervals and p-values here mean nothing; this checks that the pipeline
runs and gives a first direction. Full run: `slurm/submit_exp6.sh` (9 subjects, 4 subnets for 6a, 3 for 6b).
Setting: fro norm, output readout, last 15% of the trial, hyperparameters borrowed from the other subjects,
5 seeds x 4 draws per training size (6a). 6b: subject 1, sensorimotor_1000, seed 0, k = 0 and 5 only.

## First look

1. **Few-shot does not rescue the sensorimotor connectome; the gap widens.** With CSP input it is 4 points behind
   the degree- and reciprocity-preserving nulls at 72 trials per class and about 10 points behind at 5-20.
   The bottleneck is in the reservoir, not in the number of readout samples.
2. **Mushroom body still ties** (connectome minus nulls +0 to +1.4 points at every size).
3. **Borrowed hyperparameters work.** At 72 trials per class, accuracies are within about 2 points of the
   tuned exp 4 runs for the same subjects (shuffled weights is the exception on subject 1).
4. **A randomly wired reservoir beats CSP+LDA at 5 trials per class on sensorimotor** (+5 points, 2 subjects).
   That is a property of the reservoir pipeline, not of the connectome (F3 in the design doc).
5. **The raw-envelope input is weak** (about 0.4-0.5 at 72 trials, 20+ points below CSP+LDA), because only 10% of
   neurons get input and the readout is far from them. It still gives the same sign of the connectome gap, but
   it is a weak sensitivity check.
6. **Cross-subject (one subject, one seed):** the sensorimotor connectome is 5-6 points *above* the nulls with no
   target calibration. One data point only; this is the comparison to watch in the full run.
