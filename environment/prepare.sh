#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
test ! -e workshop.env
test -n "${EXPECTED_API:?expected API URL from the cluster owner}"
test "$(oc whoami --show-server)" = "$EXPECTED_API"
test -n "${WORKSHOP_HELPER_IP:?private host IP}"
test -n "${WORKSHOP_CA:?trusted public CA path}"
test -r "$WORKSHOP_CA"
openssl x509 -in "$WORKSHOP_CA" -noout -subject
printf 'PROFILE=dedicated\nAPI_SERVER=%s\nSTORAGE_CLASS=%s\nTOOLS_IMAGE=\nINGRESS_CA=%s\nAPPROVE_PLANS=false\n' "$EXPECTED_API" "${STORAGE_CLASS:-nfs-csi}" "$WORKSHOP_CA" >workshop.env
source integrations/context.sh
make plan doctor
python3 environment/lease-check.py
python3 tests/s0.py
python3 environment/channel.py
python3 environment/subscription.py openshift-pipelines-operator-rh latest openshift-pipelines-operator-rh.v1.25.0
