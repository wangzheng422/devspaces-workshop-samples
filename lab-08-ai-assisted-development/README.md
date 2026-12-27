# Lab 08 · Review AI changes

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Control team access](../lab-07-team-security/README.md) · [Size a pilot →](../lab-09-capacity-planning/README.md)

Developer and independent reviewer · [Lab 04](../lab-04-java-development/README.md)

In a disposable copy inspect the supplied OpenCode client policy. Use an approved provider and synthetic inputs only. Ask for one rounding change without editing any test.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [8.1 · Limit a proposed change](steps/01-limit-a-proposed-change/README.md) — Allow reads of the source and test. Ask before editing Order.java. Preserve the original.

- [8.1a · Propose a change with OpenCode](../integrations/opencode/README.md) — Generate a change in a separate copy. Match model calls, tool results and the diff. Keep provider credentials outside the workspace.

- [8.2 · Reject and compare](steps/02-reject-and-compare/README.md) — In a separate clean copy, choose Reject. Compare the files byte for byte to verify that no write occurred.

- [8.3 · Verify outside the workspace](steps/03-verify-outside-the-workspace/README.md) — Review the one-line rounding change. Compare protected tests, run them and retain the reviewed commit.

- [8.4 · Verify in a separate sandbox (optional)](../integrations/openshell/README.md) — The assistant stays in the workspace. A script transfers selected files. An external supervisor records access. Hosting a full workspace is a future option.

## Files to inspect

- [ci-run.sh](ci-run.sh)
- [ci.yaml](ci.yaml)
- [managed-settings.json](managed-settings.json)
- [optional-sandbox.md](optional-sandbox.md)
- [permissions.json](permissions.json)
- [review.py](review.py)
- [sandbox-policy.yaml.in](sandbox-policy.yaml.in)

[Compare the final state](final-state/README.md)
