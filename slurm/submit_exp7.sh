#!/bin/bash
# Experiment 7 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp7.sh
# Mechanism of the connectome-vs-null gap. Needs the experiment-7 subnets:
#   python scripts/extract_subnets.py --data-dir data/malecns-v1.0 --mechanism
# 7a  decoding, fro norm, exp4 rho grid, 5 seeds, no baselines:
#     mushroom_body_dio / central_complex_dio (disjoint input and readout neurons) x 500/1000/2000, and
#     mb_circuit (PN -> KC -> MBON + APL) x 500/1000/2000 with circuit nulls, with and without k-WTA (10% of KCs)
# 7b  cell-type lesions (connectome vs degree-preserving), fro norm: original mushroom_body_{500,1000,2000}
#     (pools nonio and all), mushroom_body_dio_1000 and mb_circuit_1000
# 7d  dynamics of the nine exp4/5 subnets at their tuned hyperparameters: participation ratio of the states,
#     leading-eigenvector localisation (IPR) and dense-core statistics, linear memory capacity
# Results go to results/exp7/{decoding,lesions}/<subnet>/ (k-WTA runs: results/exp7/kwta/decoding/); analyse with
#   python scripts/analyze_exp7.py --exp45 <exp4/5 results> --exp7 results/exp7 --out docs/results_exp7
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
mkdir -p logs
sub() {  # sub <kind> <subnet> <jobname> <time> [extra args...]
  local kind=$1 net=data/subnets/$2 name=$3 time=$4; shift 4
  [ -f "$net.W.npz" ] || { echo "missing $net (run extract_subnets.py --mechanism)"; exit 1; }
  local id
  id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time="$time" --job-name="$name" \
       slurm/run_subject.sbatch "$kind" "$net" "${TAG:-exp7}" "$@")
  echo "$kind $2 $*: $id"
}
for size in 500 1000 2000; do
  for region in mushroom_body_dio central_complex_dio; do
    sub decoding "${region}_$size" "fx7a-${region:0:2}d$size" 04:00:00 --norm fro --rho $RHO --baselines \
        --wirings connectome degree_preserving reciprocity_preserving erdos_renyi no_recurrence
  done
  sub decoding "mb_circuit_$size" "fx7a-ci$size" 04:00:00 --norm fro --rho $RHO --baselines \
      --wirings connectome degree_preserving reciprocity_preserving pn_kc_random no_apl erdos_renyi no_recurrence
  TAG=exp7/kwta sub decoding "mb_circuit_$size" "fx7a-ck$size" 04:00:00 --norm fro --rho $RHO --baselines --kwta 0.1 --tag kwta0.1 \
      --wirings connectome degree_preserving pn_kc_random erdos_renyi
done
for size in 500 1000 2000; do
  sub lesions "mushroom_body_$size" "fx7b-mb$size" 04:00:00 --norm fro --rho $RHO --pools nonio all
done
sub lesions mushroom_body_dio_1000 fx7b-mbd1000 04:00:00 --norm fro --rho $RHO --pools nonio all
sub lesions mb_circuit_1000 fx7b-ci1000 04:00:00 --norm fro --rho $RHO --pools nonio all
# 7d dynamics at each wiring's exp4/5-tuned hyperparameters (needs results/exp{4,5}_fro/decoding/ from before)
for size in 500 1000 2000; do
  for region in sensorimotor mushroom_body central_complex; do
    sub dynamics "${region}_$size" "fx7d-${region:0:2}$size" 02:00:00 --norm fro
  done
done
squeue -u "$USER"
