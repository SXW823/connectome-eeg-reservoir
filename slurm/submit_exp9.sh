#!/bin/bash
# Experiment 9 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp9.sh
# Is the length of the input -> readout paths the cause of the connectome's deficit? Settings as in experiment 8 (fro norm,
# exp4 rho grid, 5 seeds, no baselines); connectome and degree_preserving come from exp4 (exp8 showed exact reruns).
# Results: results/exp9/{decoding,dynamics}/<subnet>/; analyse with scripts/analyze_exp9.py.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
W="hops_short hops_short_sham hops_fixed hops_fixed_q4 hops_free"
mkdir -p logs
for size in 500 1000 2000; do
  for region in sensorimotor central_complex; do
    net=data/subnets/${region}_$size
    [ -f "$net.W.npz" ] || { echo "missing $net (run extract_subnets.py)"; exit 1; }
    id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=05:00:00 --job-name="fx9-${region:0:2}$size" \
         slurm/run_subject.sbatch decoding "$net" exp9 --norm fro --rho $RHO --baselines --wirings $W)
    dy=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=03:00:00 --dependency="aftercorr:$id" \
         --job-name="fx9d-${region:0:2}$size" \
         slurm/run_subject.sbatch dynamics "$net" exp9 --norm fro --tuned-folders exp9 --wirings $W)
    echo "${region}_$size: decoding $id, dynamics $dy"
  done
done
squeue -u "$USER"
