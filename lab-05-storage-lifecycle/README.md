# Lab 05 · Resume your work

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Fix the one-cent error](../lab-04-java-development/README.md) · [Reconcile in Python →](../lab-06-python-notebook/README.md)

Developer and storage owner · [Lab 01](../lab-01-first-workspace/README.md)

Use a personal persistent workspace. Write a unique marker in the project and save the printed hash outside the workspace.

![Where this lab runs](overview-en.svg)

## Follow the steps

1. [Preserve the work](steps/01-preserve-the-work/README.md) — Record workspace name, DevWorkspace UID, PVC UID and pod UID from the project.

2. [Stop and recover](steps/02-stop-and-recover/README.md) — Compare the hash for persistence. On ephemeral storage record actual presence or absence instead of assuming the result.

3. [Measure actual readiness](steps/03-measure-actual-readiness/README.md) — Record the timestamps. A retained 10 GiB claim still uses storage after CPU requests disappear.

## Files to inspect

- [inspect.sh](inspect.sh)
- [marker.sh](marker.sh)

[Compare the final state](final-state/README.md)
