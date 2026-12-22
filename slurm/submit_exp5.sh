#!/bin/bash
# Experiment 5 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp5.sh
# Adds the degree- and reciprocity-preserving null on all nine subnets under both normalisations, with the
# experiment-4 grid. Other wirings are not rerun: with the same seeds and grid they are identical to exp4.
# Results go to results/exp5_{radius,fro}/; analyze_exp4.py merges them with exp4. 18 arrays x 9 subjects.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
mkdir -p logs
for norm in radius fro; do
  for size in 500 1000 2000; do
    for region in sensorimotor mushroom_body central_complex; do
      net="data/subnets/${region}_${size}"
      [ -f "$net.W.npz" ] || { echo "missing $net"; exit 1; }
      id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=03:00:00 \
           --job-name="fx5-${norm:0:3}-${region:0:2}$size" \
           slurm/run_subject.sbatch decoding "$net" "exp5_$norm" --norm "$norm" --rho $RHO --baselines \
           --wirings reciprocity_preserving)
      echo "decoding $norm ${region}_${size}: $id"
    done
  done
done
squeue -u "$USER"
