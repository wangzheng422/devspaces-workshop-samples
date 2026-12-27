# Lab 07 · Control team access

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Reconcile in Python](../lab-06-python-notebook/README.md) · [Review AI changes →](../lab-08-ai-assisted-development/README.md)

Administrator and two users · [Lab 03](../lab-03-enterprise-environment/README.md)

Use two synthetic users. Verify each project in Workspaces. An administrator checks the specified teaching object with impersonation.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [7.1 · Differentiate identity and permissions](steps/01-differentiate-identity-and-permissions/README.md) — Grant temporary read access to one object. After removing the binding, repeat the read and expect Forbidden.

- [7.1a · Prepare the order service and control](../integrations/orders/README.md) — Verify HTTPS using the trusted certificate chain. Then test from the team project.

- [7.2 · Isolate the order API](steps/02-isolate-the-order-api/README.md) — Keep the same pod. Make new connections. Team B loses access to orders but retains package access.

- [7.3 · Check the storage budget](steps/03-check-the-storage-budget/README.md) — Dry-run the oversized claim in the personal project. Check the reason for rejection. No volume is allocated.

## Files to inspect

- [check.sh](check.sh)
- [closed-api.yaml](closed-api.yaml)
- [over-budget.yaml](over-budget.yaml)
- [permissions.sh](permissions.sh)
- [quota.yaml.in](quota.yaml.in)
- [team.yaml.in](team.yaml.in)

[Compare the final state](final-state/README.md)
