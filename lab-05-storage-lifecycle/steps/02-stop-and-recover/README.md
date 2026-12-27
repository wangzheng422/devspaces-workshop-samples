# 5.2 · Stop and recover

[Lab 05 · Resume your work](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and storage owner

![IDE → PVC → NFS](../../diagram-en.svg)

Select Workspaces → Actions → Stop Workspace. Wait for Stopped. Click Open on the original row. Repeat on a disposable ephemeral copy using an expendable marker.

![Choose Stop Workspace on the original entry.](../../../visuals/screens/stop-menu.png)

Choose Stop Workspace on the original entry.

![Workspaces → Actions → Stop Workspace → Stopped](../../../visuals/screens/stopped.png)

System detail · Workspaces → Actions → Stop Workspace → Stopped

**Slide 50 · Stop compute and retain the claim**

![Stop compute and retain the claim](../../../visuals/slides/en/50.jpg)

```bash
sha256sum .resume-marker
```

**Example output**

```text
3af87dbcbaae7aaf468dd558175e079916981dc003cbbbb9f11b7e52b5d772b3  .resume-marker
```

Compare the complete hash with your saved value.

```bash
git status --short
```

**Example output**

```text
?? .resume-marker
```

The marker must still be present.

The question marks mark an untracked file. Ephemeral storage may yield No such file or directory.

## Expected result

Compare the hash for persistence. On ephemeral storage record actual presence or absence instead of assuming the result.

## If it fails

If slow inspect VolumePermissionChangeInProgress, /checode and /projects. Do not delete the claim.

[← 5.1 · Preserve the work](../01-preserve-the-work/README.md) · [→ 5.3 · Measure actual readiness](../03-measure-actual-readiness/README.md)
