#!/usr/bin/env bash
# Explicit stages allow the instructor to inspect the console between changes.
set -euo pipefail
cd "$(dirname "$0")/.."
step=${1:?prepare, identity, registry, platform, tools or verify}
case "$step" in
 prepare) exec bash environment/prepare.sh;;
 identity)
    bash integrations/keycloak/install.sh
    bash integrations/keycloak/configure.sh
    bash integrations/keycloak/verify.sh
    ;;
 registry)
    source integrations/context.sh
    test "$(oc get sc nfs-csi -o jsonpath='{.provisioner}')" = nfs.csi.k8s.io
    API_SERVER="$EXPECTED_API" DEDICATED_REGISTRY=create bash environment/registry-setup.sh
    ;;
 platform) make install;make verify;python3 environment/verify-release.py;;
 tools) make publish-tools;make verify;;
 verify) make verify;python3 environment/verify-release.py;;
 *) echo "Unknown stage: $step" >&2;exit 2;;
esac
