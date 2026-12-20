#!/bin/bash
# One-time setup on a BlueBEAR login node, run from the repository root:  bash slurm/setup_bluebear.sh
set -euo pipefail
module purge
module load bear-apps/2023a
module load Python/3.11.3-GCCcore-12.3.0
python -m venv "$HOME/venvs/flyres"
source "$HOME/venvs/flyres/bin/activate"
pip install --upgrade pip
pip install -e ".[test]"
pytest -q
bash scripts/download_connectome.sh data/malecns-v1.0
python scripts/extract_subnets.py --data-dir data/malecns-v1.0
# pre-download the EEG once on the login node (compute nodes may have no internet)
export MNE_DATA="$PWD/data/mne"; mkdir -p "$MNE_DATA" logs
python -c "import mne; mne.set_config('MNE_DATA','$MNE_DATA'); from moabb.datasets import BNCI2014_001; BNCI2014_001().get_data(subjects=list(range(1,10)))"
echo "setup done"
