#!/usr/bin/env bash
# Isolated namespace only. Refuse to replace existing objects.
set -euo pipefail
: "${TEAM_B:?exercise project}"
: "${USER_A:?synthetic test user}"
: "${API_SERVER:?expected server}"
test "$(oc whoami --show-server)" = "$API_SERVER"
[[ "$TEAM_B" =~ ^[a-z0-9-]+-devspaces$ && "$USER_A" =~ ^[a-zA-Z0-9-]+$ ]]
test "$(oc get namespace "$TEAM_B" -o jsonpath='{.metadata.labels.workshop-scope}')" = exercise
check(){ oc -n "$TEAM_B" auth can-i get configmap/handbook --as="$USER_A"; }
if check;then exit 2;else test "$?" = 1;fi
oc -n "$TEAM_B" create cm handbook --from-literal=topic=orders
trap 'oc -n "$TEAM_B" delete configmap handbook' EXIT
oc -n "$TEAM_B" create role handbook-reader --verb=get --resource=configmaps --resource-name=handbook
trap 'oc -n "$TEAM_B" delete role handbook-reader;oc -n "$TEAM_B" delete cm handbook' EXIT
oc -n "$TEAM_B" create rolebinding temporary-handbook --role=handbook-reader --user="$USER_A"
trap 'oc -n "$TEAM_B" delete rolebinding temporary-handbook --ignore-not-found;oc -n "$TEAM_B" delete role handbook-reader;oc -n "$TEAM_B" delete cm handbook' EXIT
check
oc -n "$TEAM_B" get cm handbook --as="$USER_A" -o jsonpath='{.data.topic}{"\n"}'
oc -n "$TEAM_B" delete rolebinding temporary-handbook
if check;then exit 3;else test "$?" = 1;fi
if answer=$(oc -n "$TEAM_B" get cm handbook --as="$USER_A" -o name 2>&1);then exit 4;fi
grep -i forbidden <<<"$answer"
