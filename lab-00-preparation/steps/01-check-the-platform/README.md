# 0.1 · Check the platform

[Lab 00 · Prepare an isolated classroom](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator

![Administrator → OpenShift → Dev Spaces](../../diagram-en.svg)

Run these on an authenticated administration workstation. Match the API URL and check the storage provisioner before creating anything.

```bash
oc whoami --show-server
```

**Example output**

```text
https://api.ws.example.invalid:6443
```

```bash
oc get clusterversion
```

**Example output**

```text
NAME      VERSION   AVAILABLE   PROGRESSING   SINCE   STATUS
version   4.22.27   True        False         20m     Cluster version is 4.22.27
```

```bash
oc get co
```

**Example output · illustrative excerpt**

```text
NAME             VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE
authentication   4.22.27   True        False         False      13m
console          4.22.27   True        False         False      12m
```

Two rows shown. Check every operator in your own list.

```bash
oc get sc
```

**Example output · illustrative excerpt**

```text
NAME                PROVISIONER      RECLAIMPOLICY   VOLUMEBINDINGMODE   ALLOWVOLUMEEXPANSION   AGE
nfs-csi (default)   nfs.csi.k8s.io   Retain          Immediate           true                   15m
```

## Expected result

The version has completed, no operator is degraded and the chosen class is present.

## If it fails

If the API is intermittent, wait for the infrastructure owner. Do not install on a partial cluster.

[Install the platform](../02-install-the-platform/README.md) · [Final state](../../final-state/README.md)
