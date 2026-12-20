#!/bin/bash
# BlueBEAR array job, one task per subject (1-9). Usage:
#   sbatch --array=1-9 slurm/run_subject.sbatch decoding data/subnets/sensorimotor_1000
#   sbatch --array=1-9 slurm/run_subject.sbatch pruning  data/subnets/sensorimotor_1000
# Set your project account below (run `my_bluebear` or ask your supervisor for the account name).
#SBATCH --job-name=flyres
#SBATCH --account=CHANGE_ME
#SBATCH --qos=bbdefault
#SBATCH --time=08:00:00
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
KIND=${1:-decoding}
SUBNET=${2:-data/subnets/sensorimotor_1000}
NAME=$(basename "$SUBNET")
S=$SLURM_ARRAY_TASK_ID
if [ "$KIND" = decoding ]; then
  python scripts/run_decoding.py --subjects "$S" --subnet "$SUBNET" --seeds 0 1 2 3 4 --arm \
    --out "results/decoding/${NAME}/s${S}.csv"
else
  python scripts/run_pruning.py --subjects "$S" --subnet "$SUBNET" --seeds 0 1 2 \
    --out "results/pruning/${NAME}/s${S}.csv"
fi
