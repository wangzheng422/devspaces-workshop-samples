#!/usr/bin/env bash
# Required for all administrative actions. Never source user-supplied shell code.
set -euo pipefail
umask 077
ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")"/.. && pwd)
cd "$ROOT"
test -f workshop.env
test "$(oc whoami --show-server)" = "$(sed -n 's/^API_SERVER=//p' workshop.env)"
grep -qx PROFILE=dedicated workshop.env
test "$(oc get nodes -o json|jq '.items|length')" = 1
test "$(oc get clusterversion version -o jsonpath='{.status.desired.version}')" = 4.22.27
STATE="$ROOT/.workshop"
mkdir -p "$STATE"
test ! -L "$STATE"
cluster_uid=$(oc get clusterversion version -o jsonpath='{.metadata.uid}')
test -n "$cluster_uid"
if [[ -f "$STATE/target" ]];then test "$(cat "$STATE/target")" = "$cluster_uid";else printf '%s\n' "$cluster_uid" >"$STATE/target";fi
if [[ -s "$STATE/resources.json" ]];then test "$(jq -er .cluster "$STATE/resources.json")" = "$cluster_uid";fi
APPS=$(oc get ingress.config.openshift.io cluster -o jsonpath='{.spec.domain}')
BRIDGE=${WORKSHOP_HELPER_IP:-}
if [[ -n "$BRIDGE" ]];then
    python3 - "$BRIDGE" <<'PY'
import ipaddress,sys
a=ipaddress.IPv4Address(sys.argv[1])
assert a.is_private and not a.is_loopback and not a.is_unspecified
PY
    ip -o -4 address show|awk '{print $4}'|cut -d/ -f1|grep -Fx "$BRIDGE" >/dev/null
fi
