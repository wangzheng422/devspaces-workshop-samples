#!/usr/bin/env bash
set -eu
oc get devworkspace -o custom-columns=NAME:.metadata.name,UID:.metadata.uid,STATE:.status.phase
oc get pvc -o custom-columns=NAME:.metadata.name,UID:.metadata.uid,STATE:.status.phase
oc get pod -l controller.devfile.io/devworkspace_id -o json |jq -c '.items[]|[.metadata.name,.metadata.uid,.status.phase,[.spec.containers[].volumeMounts[]?|select(.mountPath=="/projects" or .mountPath=="/checode")]]'
oc get events --field-selector reason=VolumePermissionChangeInProgress
