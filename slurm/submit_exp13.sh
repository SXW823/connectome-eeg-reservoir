#!/bin/bash
# Experiment 13 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp13.sh
# Robustness of the claims to two design choices, protocol in docs/exp13_protocol.md. 11 arrays, 114 tasks.
#   A/B  central complex with disjoint input and readout neurons, BCI IV 2a (27 tasks) and High-Gamma (42 tasks)
#   C    glutamate excitatory instead of inhibitory, BCI IV 2a (45 tasks)
# Results: results/exp13/decoding/<subnet>/ (BCI IV 2a) and results/exp13_hgd/decoding/<subnet>/; analyse only when all runs are
# complete: scripts/analyze_exp13.py.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
mkdir -p logs
for s in $(seq 1 14); do [ -f "data/highgamma/s$s.npz" ] || { echo "missing data/highgamma/s$s.npz"; exit 1; }; done
for n in central_complex_dio_{500,1000,2000} central_complex_gluexc_{500,1000,2000} sensorimotor_gluexc_{500,1000}; do
  [ -f "data/subnets/$n.W.npz" ] || { echo "missing $n (extract_subnets.py --mechanism, make_sign_variant.py)"; exit 1; }
done
submit() {  # subnet, results folder, last subject, dataset, wirings
  local id
  id=$(sbatch --parsable --account="$ACCOUNT" --array=1-"$3" --time=06:00:00 --job-name="fx13-$1" \
       slurm/run_subject.sbatch decoding "data/subnets/$1" "$2" --dataset "$4" --norm fro --rho $RHO --baselines --wirings $5)
  echo "$1 $4: decoding $id"
}
for size in 500 1000 2000; do
  submit central_complex_dio_$size exp13 9 bci2a "shuffled_weights hops_short"
  submit central_complex_dio_$size exp13_hgd 14 highgamma "connectome degree_preserving shuffled_weights hops_short"
  submit central_complex_gluexc_$size exp13 9 bci2a "connectome degree_preserving shuffled_weights"
done
for size in 500 1000; do
  submit sensorimotor_gluexc_$size exp13 9 bci2a "connectome degree_preserving hops_short hops_short_sham"
done
squeue -u "$USER"
