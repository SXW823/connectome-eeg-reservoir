#!/bin/bash
# Submit the full step-3 batch: decoding + pruning on the three 1000-neuron subnets (6 array jobs x 9 subjects).
set -euo pipefail
for net in sensorimotor_1000 mushroom_body_1000 central_complex_1000; do
  sbatch --array=1-9 slurm/run_subject.sbatch decoding "data/subnets/$net"
  sbatch --array=1-9 slurm/run_subject.sbatch pruning  "data/subnets/$net"
done
squeue -u "$USER"
