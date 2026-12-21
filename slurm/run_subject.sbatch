#!/bin/bash
# BlueBEAR array job, one task per subject (1-9). Usage:
#   sbatch --array=1-9 slurm/run_subject.sbatch decoding data/subnets/sensorimotor_1000
#   sbatch --array=1-9 slurm/run_subject.sbatch pruning  data/subnets/sensorimotor_1000
#   sbatch --array=1-9 slurm/run_subject.sbatch decoding data/subnets/mushroom_body_500 exp4_fro --norm fro
#   sbatch --array=1-9 slurm/run_subject.sbatch fewshot  data/subnets/sensorimotor_1000 exp6   (experiment 6a)
#   sbatch --array=1-9 slurm/run_subject.sbatch loso     data/subnets/sensorimotor_1000 exp6   (experiment 6b)
#   sbatch --array=1-9 slurm/run_subject.sbatch dynamics data/subnets/sensorimotor_1000 exp7  (experiment 7d)
#   sbatch --array=1-9 slurm/run_subject.sbatch lesions  data/subnets/mushroom_body_1000 exp7  (experiment 7b)
# Optional 3rd argument: results subfolder (default: none); further arguments go to the python script.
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
TAG=${3:-}
EXTRA=("${@:4}")
ROOT=results${TAG:+/$TAG}
S=$SLURM_ARRAY_TASK_ID
if [ "$KIND" = decoding ]; then
  python scripts/run_decoding.py --subjects "$S" --subnet "$SUBNET" --seeds 0 1 2 3 4 --arm "${EXTRA[@]}" \
    --out "$ROOT/decoding/${NAME}/s${S}.csv"
elif [ "$KIND" = fewshot ]; then
  python scripts/run_fewshot.py --subjects "$S" --subnet "$SUBNET" "${EXTRA[@]}" --out "$ROOT/fewshot/${NAME}/s${S}.csv"
elif [ "$KIND" = lesions ]; then
  python scripts/run_lesions.py --subjects "$S" --subnet "$SUBNET" "${EXTRA[@]}" --out "$ROOT/lesions/${NAME}/s${S}.csv"
elif [ "$KIND" = dynamics ]; then
  python scripts/run_dynamics.py --subjects "$S" --subnet "$SUBNET" --tuned-root results "${EXTRA[@]}" \
    --out "$ROOT/dynamics/${NAME}/s${S}.csv"
elif [ "$KIND" = loso ]; then
  python scripts/run_loso.py --subjects "$S" --subnet "$SUBNET" "${EXTRA[@]}" --out "$ROOT/loso/${NAME}/s${S}.csv"
else
  python scripts/run_pruning.py --subjects "$S" --subnet "$SUBNET" --seeds 0 1 2 "${EXTRA[@]}" \
    --out "$ROOT/pruning/${NAME}/s${S}.csv"
fi
