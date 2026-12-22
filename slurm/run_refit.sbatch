#!/bin/bash
# Experiment 14, one task per subject on one core; submitted by slurm/submit_exp14.sh.
#SBATCH --qos=bbdefault
#SBATCH --time=16:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=12G
#SBATCH --output=logs/%x_%A_%a.out
set -euo pipefail
module purge; module load bluebear
module load bear-apps/2023a
module load Python/3.11.3-GCCcore-12.3.0
source "$HOME/venvs/flyres/bin/activate"
export MNE_DATA="$PWD/data/mne" MOABB_DOWNLOAD_PROVIDER=upstream OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=$SLURM_ARRAY_TASK_ID
python scripts/run_refit.py --subject "$S" --dataset "$1" --subnet "$2" --wirings "${@:3}" --out "results/exp14/$1/decoding/$(basename "$2")/s$S.csv"
