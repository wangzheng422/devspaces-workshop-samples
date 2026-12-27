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
oc create --dry-run=server -f .workshop/quota.yaml &&
oc create -f .workshop/quota.yaml
```

**Example output · V8 excerpt**

```text
clusterresourcequota.quota.openshift.io/ds07-team-a created (server dry run)
limitrange/ds07-limits created (server dry run)
resourcequota/ds07-project created (server dry run)
clusterresourcequota.quota.openshift.io/ds07-team-a created
limitrange/ds07-limits created
resourcequota/ds07-project created
```

```bash
oc -n "$PROJECT" describe quota ds07-project
```

**Example output · V8 excerpt**

```text
Name:                   ds07-project
Namespace:              lab06-devspaces
Resource                Used    Hard
--------                ----    ----
persistentvolumeclaims  1       3
requests.cpu            1080m   5
requests.memory         2368Mi  12Gi
requests.storage        10Gi    30Gi
```

```bash
oc -n "$PROJECT" get quota
```

**Example output · illustrative excerpt**

```text
NAME           AGE   REQUEST
ds07-project   1m    requests.storage: 10Gi/30Gi
```

```bash
oc -n "$PROJECT" create --dry-run=server -f lab-07-team-security/over-budget.yaml
```

**Example output · expected failure**

```text
Error from server (Forbidden): error when creating "lab-07-team-security/over-budget.yaml": persistentvolumeclaims "classroom-quota-check" is forbidden: exceeded quota: ds07-project, requested: requests.storage=31Gi, used: requests.storage=10Gi, limited: requests.storage=30Gi
```

## Expected result

Under the 30 GiB quota a 31 GiB request is rejected. No volume should be created.

## If it fails

A missing StorageClass or lack of permission is not a quota rejection. Read the specific reason.

[Isolate the order API](../02-isolate-the-order-api/README.md) · [Final state](../../final-state/README.md)
