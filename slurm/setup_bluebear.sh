#!/bin/bash
# One-time setup on a BlueBEAR LOGIN node, from the repository root:  bash slurm/setup_bluebear.sh
# Only network and install steps run here (login nodes must not compute; compute nodes have no internet).
set -euo pipefail
module purge; module load bluebear
module load bear-apps/2023a
module load Python/3.11.3-GCCcore-12.3.0
[ -d "$HOME/venvs/flyres" ] || python -m venv "$HOME/venvs/flyres"
source "$HOME/venvs/flyres/bin/activate"
pip install -q --upgrade pip
pip install -q -e ".[test]"
bash scripts/download_connectome.sh data/malecns-v1.0
export MNE_DATA="$PWD/data/mne"; mkdir -p "$MNE_DATA" logs
export MOABB_DOWNLOAD_PROVIDER=upstream
python - <<PY
import mne
mne.set_config("MNE_DATA", "$MNE_DATA")
from moabb.datasets import BNCI2014_001
BNCI2014_001().get_data(subjects=list(range(1, 10)))  # downloads only
print("EEG cached in $MNE_DATA")
PY
echo "setup done"
