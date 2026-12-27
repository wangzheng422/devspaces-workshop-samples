# 7.2 · Isolate the order API

[Lab 07 · Control team access](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Administrator and two users

![Workspace → Egress policy → Order API](../../diagram-en.svg)

On isolated namespaces only, review the template with the network owner. Substitute the approved synthetic endpoint CIDR. Keep a working package mirror for both teams.

```bash
oc get adminnetworkpolicy
```

**Example output · illustrative excerpt**

```text
NAME                       AGE
ds07-restrict-team-b       2m
ds07-block-synthetic-api   2m
```

```bash
oc get ns -L ds07-team
```

**Example output · illustrative excerpt**

```text
NAME              STATUS   AGE   DS07-TEAM
lab07-devspaces   Active   12m   b
```

**V8 connectivity results · A, B, A using the same pod**

```text
ok
ok
Allowed DS-07 130.01
ok
B blocked, curl 28
ok
Allowed DS-07 130.01
```

## Expected result

Compare new requests A → B → A using the same pod. Orders succeed, time out and recover while packages stay reachable.

## If it fails

A timeout alone proves nothing. Record the client, DNS, backend health and policy state.

[Differentiate identity and permissions](../01-differentiate-identity-and-permissions/README.md) · [Check the storage budget](../03-check-the-storage-budget/README.md) · [Final state](../../final-state/README.md)
