#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
test "${CONFIRM_CLUSTER_UID:-}" = "$cluster_uid"
cd "$STATE/os"
test "$(oc get ns openshell -o jsonpath='{.metadata.uid}')" = "$(cat private/namespace.uid)"
test ! -n "$(oc -n openshell get sandboxes.agents.x-k8s.io -o name)"
live/helm uninstall openshell -n openshell
oc -n ds-workshop-lab5 delete rolebinding workshop-sandbox-reader
oc -n openshell delete -f platform/os-db.yaml
oc -n openshell delete secret oslab-db
echo 'Retaining namespace, controller, CRDs and persistent data for separate owner review.'
