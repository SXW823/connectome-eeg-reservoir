#!/usr/bin/env bash
# Download the three MaleCNS v1.0 tables we need (~570 MB) from the public Janelia bucket.
set -euo pipefail
DEST=${1:-data/malecns-v1.0}
mkdir -p "$DEST"
BASE=https://storage.googleapis.com/flyem-male-cns/v1.0/connectome-data/flat-connectome
for f in body-annotations-male-cns-v1.0-minconf-0.5.feather \
         body-neurotransmitters-male-cns-v1.0.feather \
         connectome-weights-male-cns-v1.0-minconf-0.5-traced-only.feather; do
  [ -f "$DEST/$f" ] || curl -fL -o "$DEST/$f" "$BASE/$f"
done
echo "saved to $DEST"
