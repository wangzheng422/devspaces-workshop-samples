# Lab 07 · Control team access

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Reconcile in Python](../lab-06-python-notebook/README.md) · [Review AI changes →](../lab-08-ai-assisted-development/README.md)

Administrator and two users · [Lab 03](../lab-03-enterprise-environment/README.md)

Use two synthetic users. Verify each project in Workspaces. An administrator checks the specified teaching object with impersonation.

![Where this lab runs](overview-en.svg)

[Synthetic API](../integrations/orders/README.md)

## Follow the steps

1. [Differentiate identity and permissions](steps/01-differentiate-identity-and-permissions/README.md) — Record no before a temporary binding, yes during and no after removal. Compare an actual read in all three stages.

2. [Isolate the order API](steps/02-isolate-the-order-api/README.md) — Compare new requests A → B → A using the same pod. Orders succeed, time out and recover while packages stay reachable.

3. [Check the storage budget](steps/03-check-the-storage-budget/README.md) — Under the 30 GiB quota a 31 GiB request is rejected. No volume should be created.

## Files to inspect

- [check.sh](check.sh)
- [closed-api.yaml](closed-api.yaml)
- [over-budget.yaml](over-budget.yaml)
- [permissions.sh](permissions.sh)
- [quota.yaml.in](quota.yaml.in)
- [team.yaml.in](team.yaml.in)

[Compare the final state](final-state/README.md)
