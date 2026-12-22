#!/bin/bash
# Experiment 6 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp6.sh
# 6a few-shot learning curves and 6b leave-one-subject-out, fro norm, borrowed hyperparameters
# (configs/exp6_tuned_fro.csv). 3 regions x 1000 neurons, plus sensorimotor_2000 for 6a. 7 arrays x 9 subjects.
# Results go to results/exp6/{fewshot,loso}/<subnet>/; analyse with scripts/analyze_exp6.py results/exp6 docs/results_exp6.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
mkdir -p logs
[ -f configs/exp6_tuned_fro.csv ] || { echo "missing configs/exp6_tuned_fro.csv"; exit 1; }
for net in sensorimotor_1000 mushroom_body_1000 central_complex_1000 sensorimotor_2000; do
  [ -f "data/subnets/$net.W.npz" ] || { echo "missing data/subnets/$net"; exit 1; }
  id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=03:00:00 --job-name="fx6a-${net:0:2}${net##*_}" \
       slurm/run_subject.sbatch fewshot "data/subnets/$net" exp6)
  echo "fewshot $net: $id"
done
for net in sensorimotor_1000 mushroom_body_1000 central_complex_1000; do
  id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=03:00:00 --mem=32G --job-name="fx6b-${net:0:2}${net##*_}" \
       slurm/run_subject.sbatch loso "data/subnets/$net" exp6)
  echo "loso $net: $id"
done
squeue -u "$USER"
