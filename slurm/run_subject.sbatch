#!/bin/bash
# BlueBEAR array job: one task per subject. Submit with
#   sbatch --array=1-9 slurm/run_subject.sbatch data/subnets/sensorimotor_1000
# Check the module names with `module avail Python` on BlueBEAR and set your project account.
#SBATCH --job-name=flyres
#SBATCH --account=CHANGE_ME
#SBATCH --qos=bbdefault
#SBATCH --time=04:00:00
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --output=logs/%x_%A_%a.out
set -euo pipefail
module purge
module load bear-apps/2023a
module load Python/3.11.3-GCCcore-12.3.0
source "$HOME/venvs/flyres/bin/activate"
export MNE_DATA="${MNE_DATA:-$PWD/data/mne}"
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
SUBNET=${1:-data/subnets/sensorimotor_1000}
NAME=$(basename "$SUBNET")
python scripts/run_decoding.py --subjects "$SLURM_ARRAY_TASK_ID" --subnet "$SUBNET" --seeds 0 1 2 3 4 \
  --arm --out "results/${NAME}/s${SLURM_ARRAY_TASK_ID}.csv"
