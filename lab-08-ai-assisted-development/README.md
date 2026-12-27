# Lab 08 · Review AI changes

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Control team access](../lab-07-team-security/README.md) · [Size a pilot →](../lab-09-capacity-planning/README.md)

Developer and independent reviewer · [Lab 04](../lab-04-java-development/README.md)

In a disposable copy inspect the supplied OpenCode client policy. Use an approved provider and synthetic inputs only. Ask for one rounding change without editing any test.

![Where this lab runs](overview-en.svg)

[OpenCode](../integrations/opencode/README.md) · [OpenShell](../integrations/openshell/README.md)

## Follow the steps

1. [Limit a proposed change](steps/01-limit-a-proposed-change/README.md) — Inspect the real diff and verify the account can refuse the write. Model output may vary.

2. [Reject and compare](steps/02-reject-and-compare/README.md) — Both checks have no changes. A refused request cannot roll back an earlier accepted change.

3. [Verify outside the workspace](steps/03-verify-outside-the-workspace/README.md) — Only the exact tutorial rounding fix is accepted. Altering the test file must trigger rejection. Run the independent TaskRun only after review.

## Files to inspect

- [ci-run.sh](ci-run.sh)
- [ci.yaml](ci.yaml)
- [managed-settings.json](managed-settings.json)
- [optional-sandbox.md](optional-sandbox.md)
- [permissions.json](permissions.json)
- [review.py](review.py)
- [sandbox-policy.yaml.in](sandbox-policy.yaml.in)

[Compare the final state](final-state/README.md)
