# Registry prerequisite for a dedicated SNO
Use an approved existing registry when possible. The optional initialization below is only for a new private single-node cluster whose integrated registry is Removed with no storage. A storage administrator must confirm the class supports RWX. Do not change an existing registry. This cluster-level dependency remains after classroom cleanup.

```bash
oc get configs.imageregistry.operator.openshift.io cluster -o json | jq '.spec|{managementState,storage}'
oc get sc
```

**Example output · illustrative excerpt**

```text
{
  "managementState": "Removed",
  "storage": {}
}
NAME                PROVISIONER      RECLAIMPOLICY
nfs-csi (default)   nfs.csi.k8s.io   Retain
```

If and only if both checks match, run in a fresh administrative shell.

```bash
set -euo pipefail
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
```

**Example output · V8 excerpt**

```text
true
persistentvolumeclaim/ds07-registry created
config.imageregistry.operator.openshift.io/cluster
deployment.apps/image-registry condition met
Waiting for deployment "image-registry" rollout to finish: 0 of 1 updated replicas are available...
Waiting for deployment spec update to be observed...
Waiting for deployment spec update to be observed...
Waiting for deployment "image-registry" rollout to finish: 0 out of 1 new replicas have been updated...
Waiting for deployment "image-registry" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "image-registry" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "image-registry" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "image-registry" rollout to finish: 1 old replicas are pending termination...
deployment "image-registry" successfully rolled out
NAME            STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
ds07-registry   Bound    pvc-4a349c27-efe5-493a-9b6f-d3847c9f1730   40Gi       RWX            nfs-csi        <unset>                 30s
```
