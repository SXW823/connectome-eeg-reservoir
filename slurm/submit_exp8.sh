#!/bin/bash
# Experiment 8 (run on the LOGIN node):  ACCOUNT=<project-code> bash slurm/submit_exp8.sh
# Causal test of the dense core (nulls.leading_core). fro norm, exp4 rho grid, 5 seeds, no baselines, so the runs pair
# with exp4 (sensorimotor, central_complex, mushroom_body) and exp7 (central_complex_dio) seed by seed; the connectome is
# run again to check that. degree_preserving comes from those experiments.
# Each decoding array is followed task by task (aftercorr) by the dynamics run at the hyperparameters it tuned.
# Results: results/exp8/{decoding,dynamics}/<subnet>/; analyse with scripts/analyze_exp8.py.
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
RHO="0.2 0.3 0.5 0.8 0.95 1.1 1.3 1.6 2.0 2.5 3.2"
CORE="core_shuffled core_kept core_removed"
DISSOLVE="core_dissolved sham_rewired core_dissolved_x5 sham_rewired_x5"
mkdir -p logs
for size in 500 1000 2000; do
  for region in sensorimotor central_complex central_complex_dio mushroom_body; do
    net=data/subnets/${region}_$size
    [ -f "$net.W.npz" ] || { echo "missing $net (run extract_subnets.py, also with --mechanism)"; exit 1; }
    W="connectome $CORE $DISSOLVE"
    # in the mushroom body most core neurons are input or readout neurons, so dissolving the core without touching direct
    # input -> readout synapses is not possible; it serves as the no-gap control for the other manipulations
    [ "$region" = mushroom_body ] && W="connectome $CORE"
    id=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=05:00:00 --job-name="fx8-${region:0:2}${region: -2}$size" \
         slurm/run_subject.sbatch decoding "$net" exp8 --norm fro --rho $RHO --baselines --wirings $W)
    dy=$(sbatch --parsable --account="$ACCOUNT" --array=1-9 --time=03:00:00 --dependency="aftercorr:$id" \
         --job-name="fx8d-${region:0:2}${region: -2}$size" \
         slurm/run_subject.sbatch dynamics "$net" exp8 --norm fro --tuned-folders exp8 --wirings $W)
    echo "${region}_$size: decoding $id, dynamics $dy"
  done
done
squeue -u "$USER"
