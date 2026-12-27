# 5.3 · Measure actual readiness

[Lab 05 · Resume your work](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and storage owner

If the pod stays in Init, compare PVC and pod UIDs and inspect VolumePermissionChangeInProgress events. Record the interval even if permission changes take minutes. Keep the original workspace and shared volume permissions intact.

![IDE → PVC → NFS](../../diagram-en.svg)

As project administrator read events and the idle policy. Time Open, Ready, source, first terminal response and preview separately.

```bash
oc get pvc,pod -o custom-columns='NAME:.metadata.name,UID:.metadata.uid,PHASE:.status.phase'
```

**Example output**

```text
NAME                                         UID                                    PHASE
claim-devworkspace                           778129b9-a2f5-4621-9d85-a88f29bdd6ac   Bound
workspacef2cf020b8041426c-7978c66d84-lxs8d   d8d15fcf-248c-42c4-b58e-aeb32591ae46   Running
```

```bash
oc get events --sort-by=.lastTimestamp
```

**Example output · illustrative excerpt**

```text
LAST SEEN   TYPE      REASON                             OBJECT
10s         Warning   VolumePermissionChangeInProgress   pod/workspacef2cf020b8041426c-7978c66d84-7hl7j
```

This example comes from a separate reopen. A healthy run may have no such warning.

```bash
oc -n openshift-devspaces get checluster devspaces -o jsonpath='{.spec.devEnvironments.secondsOfInactivityBeforeIdling}'
```

**Example output**

```text
1800
```

Seconds, equivalent to 30 minutes.

## Expected result

Record the timestamps. A retained 10 GiB claim still uses storage after CPU requests disappear.

## If it fails

Verify quota and class. Observe the configured interval without other browser sessions.

[Stop and recover](../02-stop-and-recover/README.md) · [Final state](../../final-state/README.md)
