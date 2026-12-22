#!/bin/bash
# Experiment 14 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp14.sh
# The main comparisons with CSP and z-scores refitted inside every tuning fold, protocol in docs/exp14_protocol.md. 15 arrays, 215 tasks, one
# core each. Results: results/exp14/<data set>/decoding/<subnet>/; analyse only when all runs are complete: scripts/analyze_exp14.py.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
mkdir -p logs
for s in $(seq 1 14); do [ -f "data/highgamma/s$s.npz" ] || { echo "missing data/highgamma/s$s.npz"; exit 1; }; done
for s in $(seq 1 20); do [ -f "data/zhou2020/s$s.npz" ] || { echo "missing data/zhou2020/s$s.npz"; exit 1; }; done
for n in sensorimotor_{500,1000} central_complex_{500,1000,2000}; do [ -f "data/subnets/$n.W.npz" ] || { echo "missing $n"; exit 1; }; done
for d in bci2a:9 zhou2020:20 highgamma:14; do
  for n in sensorimotor_{500,1000} central_complex_{500,1000,2000}; do
    W="connectome degree_preserving shuffled_weights hops_short"
    [[ $n = sensorimotor* ]] && W="$W hops_short_sham"
    id=$(sbatch --parsable --account="$ACCOUNT" --array=1-"${d#*:}" --job-name="fx14-${d%:*}-$n" slurm/run_refit.sbatch "${d%:*}" "data/subnets/$n" $W)
    echo "${d%:*} $n: $id"
  done
done
squeue -u "$USER" | tail -n +2 | wc -l
