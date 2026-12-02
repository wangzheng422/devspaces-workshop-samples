#!/usr/bin/env bash
set -euo pipefail

echo "[preStart] Checking source volume before the workspace containers start..."

if [ ! -w /projects ]; then
  echo "[preStart] ERROR: /projects is not writable. Check PVC mount / RWX permissions." >&2
  exit 1
fi

echo "[preStart] /projects writable check passed."
