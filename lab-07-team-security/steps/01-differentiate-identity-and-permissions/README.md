# 7.1 · Differentiate identity and permissions

[Lab 07 · Control team access](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Administrator and two users

![Workspace → Egress policy → Order API](../../diagram-en.svg)

Use two synthetic users. Verify each project in Workspaces. An administrator checks the specified teaching object with impersonation.

```bash
oc whoami
```

**Example output**

```text
admin
```

Use your classroom namespace and login. The permission check below should return no.

```bash
TEAM_B=lab06-devspaces
USER_A=lab07
oc -n "$TEAM_B" auth can-i get configmap/handbook --as="$USER_A"
```

**Example output**

```text
no
```

Confirm the approved API URL and replace the example domain before running the commands. Use an isolated B project without a workshop-scope label. The script grants then revokes a temporary role. Remove only the label created for this run.

```bash
oc whoami --show-server
```

**Example output**

```text
https://api.ws.example.invalid:6443
```

```bash
oc get ns -L workshop-scope
```

**Example output**

```text
NAME              STATUS   AGE   WORKSHOP-SCOPE
lab06-devspaces   Active   10m   <none>
```

```bash
EXPECTED_API="$(oc whoami --show-server)" bash environment/classroom.sh roles
```

**Example output · observed excerpt**

```text
namespace/lab06-devspaces labeled
no
configmap/handbook created
role.rbac.authorization.k8s.io/handbook-reader created
rolebinding.rbac.authorization.k8s.io/temporary-handbook created
yes
orders
rolebinding.rbac.authorization.k8s.io "temporary-handbook" deleted from lab06-devspaces namespace
no
Error from server (Forbidden): configmaps "handbook" is forbidden: User "lab07" cannot get resource "configmaps" in API group "" in the namespace "lab06-devspaces"
role.rbac.authorization.k8s.io "handbook-reader" deleted from lab06-devspaces namespace
configmap "handbook" deleted from lab06-devspaces namespace
namespace/lab06-devspaces unlabeled
```

Compare the API with the assigned lab first. Read again after revocation.

Use the assigned example accounts lab06-devspaces and lab07. The final Forbidden confirms revocation.

**Slide 56 · Check project permissions separately**

![Check project permissions separately](../../../visuals/slides/en/56.jpg)

## Expected result

Record no before a temporary binding, yes during and no after removal. Compare an actual read in all three stages.

## If it fails

This does not prove enterprise account revocation or existing session termination.

[← Lab 07 · Control team access](../../README.md) · [→ 7.1a · Prepare the order service and control](../../../integrations/orders/README.md)
