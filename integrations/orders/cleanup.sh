#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
test "${CONFIRM_CLUSTER_UID:-}" = "$cluster_uid"
test -z "$(oc get ns -l ds07-team -o name)"
test "$(podman inspect ds07-query --format '{{index .Config.Labels "v9owner"}}')" = "$cluster_uid"
oc delete -f .workshop/team.yaml
oc delete -f lab-07-team-security/closed-api.yaml
podman stop ds07-query
podman rm ds07-query
