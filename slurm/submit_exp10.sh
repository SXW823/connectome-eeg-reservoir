#!/bin/bash
# Experiment 10 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp10.sh
# What is left of the gap after path length: where the synaptic weights sit, or direct input -> readout synapses?
# Settings as in experiments 8-9 (fro norm, exp4 rho grid, 5 seeds, no baselines). connectome, degree_preserving and
# shuffled_weights come from exp4, hops_short from exp9. Results: results/exp10/decoding/<subnet>/;
# analyse with scripts/analyze_exp10.py.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
W="weights_pre weights_post flat degree_preserving_flat direct_short hops_short_shuffled"
mkdir -p logs
for size in 500 1000 2000; do
  for region in sensorimotor central_complex; do
    net=data/subnets/${region}_$size
    [ -f "$net.W.npz" ] || { echo "missing $net (run extract_subnets.py)"; exit 1; }
    id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=05:00:00 --job-name="fx10-${region:0:2}$size" \
         slurm/run_subject.sbatch decoding "$net" exp10 --norm fro --rho $RHO --baselines --wirings $W)
    echo "${region}_$size: decoding $id"
  done
done
squeue -u "$USER"
