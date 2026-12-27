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

Match the exact API endpoint provided by your administrator.

```bash
oc get clusterversion
```

**Example output**

```text
NAME      VERSION   AVAILABLE   PROGRESSING   SINCE   STATUS
version   4.22.27   True        False         20m     Cluster version is 4.22.27
```

Confirm the target version has completed its rollout.

```bash
oc get co
```

**Example output**

```text
NAME             VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE
authentication   4.22.27   True        False         False      13m
console          4.22.27   True        False         False      12m
```

Wait for Available=True, Progressing=False and Degraded=False.

Two rows shown. Check every operator in your own list.

```bash
oc get sc
```

**Example output**

```text
NAME                PROVISIONER      RECLAIMPOLICY   VOLUMEBINDINGMODE   ALLOWVOLUMEEXPANSION   AGE
nfs-csi (default)   nfs.csi.k8s.io   Retain          Immediate           true                   15m
```

Use the actual default name as STORAGE_CLASS.

**Slide 3 · Identify the dedicated cluster**

![Identify the dedicated cluster](../../../visuals/slides/en/3.jpg)

## Expected result

The version has completed, no operator is degraded and the chosen class is present.

## If it fails

If the API is intermittent, wait for the infrastructure owner. Do not install on a partial cluster.

[← Lab 00 · Prepare an isolated classroom](../../README.md) · [→ 0.1a · Classroom sign-in (optional)](../../../integrations/keycloak/README.md)
