#!/bin/bash
# CPU job: run the tests and extract the connectome subnets (run before the experiment arrays).
#SBATCH --job-name=flyres-prep
#SBATCH --qos=bbdefault
#SBATCH --time=01:00:00
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --output=logs/%x_%j.out
set -euo pipefail
module purge; module load bluebear
module load bear-apps/2023a
module load Python/3.11.3-GCCcore-12.3.0
source "$HOME/venvs/flyres/bin/activate"
pytest -q
python scripts/extract_subnets.py --data-dir data/malecns-v1.0
