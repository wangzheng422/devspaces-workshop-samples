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
claim-devworkspace   3533778d-5da9-46f1-af37-495d2b294270   Bound
workspacee6e357663abc40a5-66f78545c8-8j8cs   17412fbe-9bd4-4dc1-8800-221f0e537796   Running
```

The claim UID stays the same and the Pod UID changes.

```bash
oc get events --sort-by=.lastTimestamp
```

**Example output**

```text
LAST SEEN   TYPE      REASON                             OBJECT
10s         Warning   VolumePermissionChangeInProgress   pod/workspacee6e357663abc40a5-7978c66d84-7hl7j
```

Look for mount and permission events.

This example comes from a separate reopen. A healthy run may have no such warning.

```bash
oc -n openshift-devspaces get checluster devspaces -o jsonpath='{.spec.devEnvironments.secondsOfInactivityBeforeIdling}'
```

**Example output**

```text
1800
```

The unit is seconds. Closing a tab does not stop a workspace.

Seconds, equivalent to 30 minutes.

![Open → Read source → Check marker → Preview](../../../visuals/screens/verify.png)

System detail · Open → Read source → Check marker → Preview

**Slide 51 · Measure four milestones on resume**

![Measure four milestones on resume](../../../visuals/slides/en/51.jpg)

## Expected result

Record the timestamps. A retained 10 GiB claim still uses storage after CPU requests disappear.

## If it fails

Verify quota and class. Observe the configured interval without other browser sessions.

[← 5.2 · Stop and recover](../02-stop-and-recover/README.md) · [→ Final state · Lab 05 · Resume your work](../../final-state/README.md)
