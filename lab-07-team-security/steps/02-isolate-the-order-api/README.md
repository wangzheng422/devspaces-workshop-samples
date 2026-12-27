# 7.2 · Isolate the order API

[Lab 07 · Control team access](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Administrator and two users

![Workspace → Egress policy → Order API](../../diagram-en.svg)

On isolated namespaces only, review the template with the network owner. Substitute the approved synthetic endpoint CIDR. Keep a working package mirror for both teams.

```bash
oc get adminnetworkpolicy
```

**Example output**

```text
NAME                       AGE
ds07-restrict-team-b       2m
ds07-block-synthetic-api   2m
```

```bash
oc get ns -L ds07-team
```

**Example output**

```text
NAME              STATUS   AGE   DS07-TEAM
lab07-devspaces   Active   12m   <none>
```

Use the preceding API check to compare all three attempts on the same Pod.

**Slide 58 · Repeat the request after a team transfer**

![Repeat the request after a team transfer](../../../visuals/slides/en/58.jpg)

## Expected result

Compare new requests A → B → A using the same pod. Orders succeed, time out and recover while packages stay reachable.

## If it fails

A timeout alone proves nothing. Record the client, DNS, backend health and policy state.

[← 7.1a · Prepare the order service and control](../../../integrations/orders/README.md) · [→ 7.3 · Check the storage budget](../03-check-the-storage-budget/README.md)
