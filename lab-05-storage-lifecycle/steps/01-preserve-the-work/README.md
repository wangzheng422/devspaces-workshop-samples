# 5.1 · Preserve the work

[Lab 05 · Resume your work](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and storage owner

![IDE → PVC → NFS](../../diagram-en.svg)

Use a personal persistent workspace. Write a unique marker in the project and save the printed hash outside the workspace.

```bash
date -u > .resume-marker
```

**Example output**

```text
(no output on success)
```

The time is your personal marker.

```bash
sha256sum .resume-marker
```

**Example output**

```text
3af87dbcbaae7aaf468dd558175e079916981dc003cbbbb9f11b7e52b5d772b3  .resume-marker
```

Keep your actual hash outside the workspace.

The date is written to the file. Save your own hash, which changes with the timestamp.

![Persistent workspace → .resume-marker → sha256sum](../../../visuals/screens/prepare.png)

System detail · Persistent workspace → .resume-marker → sha256sum

**Slide 49 · Save a file you can verify**

![Save a file you can verify](../../../visuals/slides/en/49.jpg)

## Expected result

Record workspace name, DevWorkspace UID, PVC UID and pod UID from the project.

## If it fails

Keep a backup in Git. Never use a unique copy to test data loss.

[← Lab 05 · Resume your work](../../README.md) · [→ 5.2 · Stop and recover](../02-stop-and-recover/README.md)
