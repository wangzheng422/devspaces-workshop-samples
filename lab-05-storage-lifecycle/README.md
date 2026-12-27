# Lab 05 · Resume your work

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Fix the one-cent error](../lab-04-java-development/README.md) · [Reconcile in Python →](../lab-06-python-notebook/README.md)

Developer and storage owner · [Lab 01](../lab-01-first-workspace/README.md)

Use a personal persistent workspace. Write a unique marker in the project and save the printed hash outside the workspace.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [5.1 · Preserve the work](steps/01-preserve-the-work/README.md) — Save a marker. Store its hash outside the workspace. Record the workspace, pod and claim UIDs.

- [5.2 · Stop and recover](steps/02-stop-and-recover/README.md) — In the original row select Stop Workspace. Confirm Stopped and check that the claim still exists.

- [5.3 · Measure actual readiness](steps/03-measure-actual-readiness/README.md) — Open the original entry and compare the checksum. If the pod remains in Init, inspect volume ownership events.

## Files to inspect

- [inspect.sh](inspect.sh)
- [marker.sh](marker.sh)

[Compare the final state](final-state/README.md)
