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

**Example output · expected failure**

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

**Example output · illustrative excerpt**

```text
NAME              STATUS   AGE   WORKSHOP-SCOPE
lab06-devspaces   Active   10m   <none>
```

```bash
API_SERVER=https://api.ws.example.invalid:6443
export API_SERVER TEAM_B USER_A
test "$(oc whoami --show-server)" = "$API_SERVER" &&
oc label ns "$TEAM_B" workshop-scope=exercise &&
bash lab-07-team-security/permissions.sh &&
oc label ns "$TEAM_B" workshop-scope-
```

**Example output · V8 excerpt**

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

This run used lab06-devspaces and lab07. The final Forbidden confirms revocation.

## Expected result

Record no before a temporary binding, yes during and no after removal. Compare an actual read in all three stages.

## If it fails

This does not prove enterprise account revocation or existing session termination.

[Isolate the order API](../02-isolate-the-order-api/README.md) · [Final state](../../final-state/README.md)
