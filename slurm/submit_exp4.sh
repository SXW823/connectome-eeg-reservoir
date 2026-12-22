#!/bin/bash
# Experiment 4 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp4.sh
# Is the connectome's deficit an artefact of spectral-radius normalisation and of a too-small grid?
#   exp4_radius: W / spectral radius (as in step 3), rho grid widened to 0.2-3.2 (same grid for both norms)
#   exp4_fro:    W / (||W||_F / sqrt(n)), so connectome, degree-preserving and shuffled nulls get identical gain
# Both on all nine subnets (3 regions x 500/1000/2000 neurons). Baselines are skipped: they do not depend on
# the subnet and were run in step 3. 18 arrays x 9 subjects.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
mkdir -p logs
for norm in radius fro; do
  for size in 500 1000 2000; do
    for region in sensorimotor mushroom_body central_complex; do
      net="data/subnets/${region}_${size}"
      [ -f "$net.W.npz" ] || { echo "missing $net (run scripts/extract_subnets.py)"; exit 1; }
      id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --job-name="fx4-${norm:0:3}-${region:0:2}$size" \
           slurm/run_subject.sbatch decoding "$net" "exp4_$norm" --norm "$norm" --rho $RHO --baselines)
      echo "decoding $norm ${region}_${size}: $id"
    done
  done
done
squeue -u "$USER"
