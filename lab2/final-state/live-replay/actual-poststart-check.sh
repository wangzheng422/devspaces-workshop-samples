#!/usr/bin/env bash
set -euo pipefail

echo "=== Dev Spaces 3.31 postStart Audit ($(date -Iseconds)) ==="
echo "Working Dir: $(pwd)"
echo "TARGET_DIR: ${WORKSPACE_TARGET_DIR:-/projects}"
echo "OAuth User (oc whoami): $(oc whoami 2>/dev/null || echo 'unavailable')"
echo "Git remote names:"
git -C /projects/app-backend remote 2>/dev/null || echo "no git remote"

# Check PostgreSQL sidecar readiness on 127.0.0.1:5432
if command -v pg_isready >/dev/null 2>&1; then
  pg_isready -h "${DB_HOST:-127.0.0.1}" -p "${DB_PORT:-5432}" || echo "PostgreSQL still warming up"
else
  (echo >/dev/tcp/"${DB_HOST:-127.0.0.1}"/"${DB_PORT:-5432}") 2>/dev/null && echo "TCP 5432 reachable" || echo "TCP 5432 not ready yet"
fi

# Check fuse-overlayfs availability
if [ -e /dev/fuse ]; then
  echo "/dev/fuse present: rootless podman fuse-overlayfs ready"
else
  echo "WARNING: /dev/fuse missing; check disableContainerBuildCapabilities"
fi
