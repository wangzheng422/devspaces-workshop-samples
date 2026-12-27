#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
test "${CONFIRM_CLUSTER_UID:-}" = "$cluster_uid"
test -n "${AI_NAMESPACE:?choose the dedicated lab account namespace}"
[[ "$AI_NAMESPACE" =~ ^lab[0-9]{2}-devspaces$ ]]
oc -n "$AI_NAMESPACE" get dw -o json |jq -r '.items[]|select(.spec.started==true)|[.metadata.name,.metadata.uid]|@tsv'|
while read -r name uid;do
  oc -n "$AI_NAMESPACE" patch dw "$name" --type=json -p "$(jq -nc --arg u "$uid" '[{op:"test",path:"/metadata/uid",value:$u},{op:"replace",path:"/spec/started",value:false}]')"
done
echo 'Workspace stopping. Revoke the provider credential and keep the reviewed branch.'
