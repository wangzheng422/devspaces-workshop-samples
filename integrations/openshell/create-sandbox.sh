#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
cd "$STATE/os"
set -euo pipefail
name=${1:?name}
test "$name" = ds07-demo || [[ "$name" =~ ^ds07-(run|task)[0-9]+$ ]]
export XDG_CONFIG_HOME=$STATE/os/private/client
os(){ live/openshell -g ds07 "$@"; }
ns=openshell
test "$(oc get ns "$ns" -o jsonpath='{.metadata.uid}')" = "$(cat private/namespace.uid)"
oc -n "$ns" get deployment openshell -o json | jq -e 'any(.spec.template.spec.containers[].env[]?; .name=="OPENSHELL_K8S_WORKSPACE_VOLUME" and .value=="empty_dir")' >/dev/null
image=$(oc -n ds-workshop-lab5 get istag enterprise-udi:3.32.1 -o jsonpath='{.image.metadata.name}')
test -n "$image"
os sandbox create --from "image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@$image" --name "$name" --no-auto-providers --detach --policy ds07-policy.yaml --cpu 1 --memory 2048Mi --timeout 360 >"$name-create.log" 2>&1 || { tail -8 "$name-create.log";exit 1; }
oc -n "$ns" get pod "default--$name" -o json | jq -e 'any(.spec.volumes[]; .name=="workspace" and .emptyDir!=null)' >/dev/null
os sandbox list
