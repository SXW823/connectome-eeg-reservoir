#!/bin/bash
# BlueBEAR array job, one task per subject (1-9). Usage:
#   sbatch --array=1-9 slurm/run_subject.sbatch decoding data/subnets/sensorimotor_1000
#   sbatch --array=1-9 slurm/run_subject.sbatch pruning  data/subnets/sensorimotor_1000
# The project account is passed by submit_all.sh (--account); `my_bluebear` lists yours.
#SBATCH --job-name=flyres
#SBATCH --qos=bbdefault
#SBATCH --time=08:00:00
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --output=logs/%x_%A_%a.out
set -euo pipefail
module purge; module load bluebear
module load bear-apps/2023a
module load Python/3.11.3-GCCcore-12.3.0
source "$HOME/venvs/flyres/bin/activate"
export MNE_DATA="$PWD/data/mne"
export MOABB_DOWNLOAD_PROVIDER=upstream  # use local cache, never try the NEMAR mirror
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
