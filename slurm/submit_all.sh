#!/bin/bash
# Submit the step-3 batch on the LOGIN node:  ACCOUNT=<project-code> bash slurm/submit_all.sh
# prepare (tests + subnets) -> decoding and pruning arrays on three 1000-neuron subnets (6 arrays x 9 subjects).
set -euo pipefail
: "${ACCOUNT:?set ACCOUNT to your BlueBEAR project code (see my_bluebear)}"
mkdir -p logs
PREP=$(sbatch --parsable --account="$ACCOUNT" slurm/prepare.sbatch)
echo "prepare: $PREP"
for net in sensorimotor_1000 mushroom_body_1000 central_complex_1000; do
  for kind in decoding pruning; do
    id=$(sbatch --parsable --account="$ACCOUNT" --dependency=afterok:"$PREP" --array=1-9 \
         slurm/run_subject.sbatch "$kind" "data/subnets/$net")
    echo "$kind $net: $id"
  done
done
squeue -u "$USER"
