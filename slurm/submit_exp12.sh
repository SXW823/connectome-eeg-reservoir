#!/bin/bash
# Experiment 12 (run on the LOGIN node, after scripts/prepare_highgamma.py):  ACCOUNT=<project-code> bash slurm/submit_exp12.sh
# Second frozen replication, High-Gamma Dataset (14 subjects), protocol in docs/exp12_protocol.md. 6 arrays x 14 subjects.
# Results: results/exp12/decoding/<subnet>/; analyse only when all runs are complete: scripts/analyze_exp12.py.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
W="connectome degree_preserving shuffled_weights hops_short hops_short_sham hops_fixed hops_free weights_pre"
mkdir -p logs
for s in $(seq 1 14); do [ -f "data/highgamma/s$s.npz" ] || { echo "missing data/highgamma/s$s.npz"; exit 1; }; done
[ -f configs/exp12_gate.csv ] || { echo "missing configs/exp12_gate.csv (prepare_highgamma.py --gate)"; exit 1; }
for size in 500 1000 2000; do
  for region in sensorimotor central_complex; do
    net=data/subnets/${region}_$size
    [ -f "$net.W.npz" ] || { echo "missing $net (run extract_subnets.py)"; exit 1; }
    B=""; [ "$net" = data/subnets/sensorimotor_500 ] && B=csp_lda
    id=$(sbatch --parsable --account="$ACCOUNT" --array=1-14 --time=06:00:00 --job-name="fx12-${region:0:2}$size" \
         slurm/run_subject.sbatch decoding "$net" exp12 --dataset highgamma --norm fro --rho $RHO --baselines $B --wirings $W)
    echo "${region}_$size: decoding $id"
  done
done
squeue -u "$USER"
