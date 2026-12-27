# 7.3 · Check the storage budget

[Lab 07 · Control team access](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Administrator and two users

![Workspace → Egress policy → Order API](../../diagram-en.svg)

After reviewing the dedicated quota template, ask the administrator to use a server-side dry run for the sample claim.

Set PROJECT to your dedicated exercise namespace. If ds07-project exists, skip creation and inspect the quota.

On the admin host check PROJECT is a dedicated personal namespace. Validate the rendered template, create the reviewed quotas, then dry-run the claim below. Stop if an object already exists.

```bash
oc get ns "$PROJECT"
```

**Example output**

```text
NAME              STATUS   AGE
lab06-devspaces   Active   20m
```

```bash
sed "s/WORKSPACE_NAMESPACE/$PROJECT/g" lab-07-team-security/quota.yaml.in > .workshop/quota.yaml
```

**Example output**

```text
(no output on success)
```

Check the namespace and limits.

```bash
oc create --dry-run=server -f .workshop/quota.yaml
```

**Example output**

```text
clusterresourcequota.quota.openshift.io/ds07-team-a created (server dry run)
limitrange/ds07-limits created (server dry run)
resourcequota/ds07-project created (server dry run)
```

Review all three dry-run results first.

```bash
oc create -f .workshop/quota.yaml
```

**Example output · observed excerpt**

```text
clusterresourcequota.quota.openshift.io/ds07-team-a created
limitrange/ds07-limits created
resourcequota/ds07-project created
```

Never replace an existing policy.

```bash
oc -n "$PROJECT" get quota ds07-project
```

**Example output · observed excerpt**

```text
NAME           REQUEST                                                                                                         LIMIT   AGE
ds07-project   persistentvolumeclaims: 1/3, requests.cpu: 1080m/5, requests.memory: 2368Mi/12Gi, requests.storage: 10Gi/30Gi           5s
```

Check the 30Gi project limit.

```bash
oc -n "$PROJECT" get quota
```

**Example output**

```text
NAME           AGE   REQUEST
ds07-project   1m    requests.storage: 10Gi/30Gi
```

```bash
oc -n "$PROJECT" create --dry-run=server -f lab-07-team-security/over-budget.yaml
```

**Example output**

```text
Error from server (Forbidden): error when creating "lab-07-team-security/over-budget.yaml": persistentvolumeclaims "classroom-quota-check" is forbidden: exceeded quota: ds07-project, requested: requests.storage=31Gi, used: requests.storage=10Gi, limited: requests.storage=30Gi
```

**Slide 59 · Test the quota without allocating a disk**

![Test the quota without allocating a disk](../../../visuals/slides/en/59.jpg)

## Expected result

Under the 30 GiB quota a 31 GiB request is rejected. No volume should be created.

## If it fails

A missing StorageClass or lack of permission is not a quota rejection. Read the specific reason.

[← 7.2 · Isolate the order API](../02-isolate-the-order-api/README.md) · [→ Final state · Lab 07 · Control team access](../../final-state/README.md)
