#!/usr/bin/env bash
# Dedicated lab only. Deliberately separate from the application installer.
set -euo pipefail
test -n "${API_SERVER:?Set the expected API endpoint}"
test "$API_SERVER" = "$(oc whoami --show-server)"
test "$(oc get nodes -o json|jq '.items | length')" = 1
test "${DEDICATED_REGISTRY:-}" = "create"
ns=openshift-image-registry
oc get config.imageregistry.operator.openshift.io cluster -o json | jq -e '.spec.managementState=="Removed" and ((.spec.storage//{})|length==0)'
cat <<'YAML' | oc create -f -
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: ds07-registry
  namespace: openshift-image-registry
spec:
  accessModes: [ReadWriteMany]
  storageClassName: nfs-csi
  resources:
    requests:
      storage: 40Gi
YAML
oc patch config.imageregistry.operator.openshift.io cluster --type=merge -p '{"spec":{"managementState":"Managed","replicas":1,"storage":{"pvc":{"claim":"ds07-registry"}}}}' -o name
oc -n "$ns" wait --for=create deployment/image-registry --timeout=180s
oc -n "$ns" rollout status deployment/image-registry --timeout=180s
oc -n "$ns" get pvc ds07-registry
