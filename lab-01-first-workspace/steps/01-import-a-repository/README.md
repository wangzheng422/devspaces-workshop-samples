# 1.1 · Import a repository

[Lab 01 · Open your first workspace](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

![Browser → Dev Spaces → Workspace](../../diagram-en.svg)

Sign in with your assigned account. Select Create Workspace → Git repo URL. Paste the instructor’s a.git URL and click Create & Open. Verify the source before Continue.

```bash
pwd
```

**Example output**

```text
/projects/a
```

```bash
git rev-parse HEAD
```

**Example output**

```text
1f37b4e2e95980030258f0efece203661875155f
```

```bash
ls -1
```

**Example output**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
```

## Expected result

In Explorer open Order.java. Read RoundingMode.DOWN and compare HEAD with the instructor’s recorded commit.

## If it fails

A Running workspace without source needs clone logs and repository access checks.

[Resume the original entry](../02-resume-the-original-entry/README.md) · [Final state](../../final-state/README.md)
