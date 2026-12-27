# 1.1 · Import a repository

[Lab 01 · Open your first workspace](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

![Browser → Dev Spaces → Workspace](../../diagram-en.svg)

Sign in with your assigned account. Select Create Workspace → Git repo URL. Paste the instructor’s a.git URL and click Create & Open. Verify the source before Continue.

![Dashboard → Create Workspace → Git Repo URL](../../../visuals/screens/input.png)

System detail · Dashboard → Create Workspace → Git Repo URL (private address hidden)

**Slide 8 · Import a repository for the first time**

![Import a repository for the first time](../../../visuals/slides/en/8.jpg)

```bash
pwd
```

**Example output**

```text
/projects/a
```

Work in the checked-out order project.

```bash
git rev-parse HEAD
```

**Example output**

```text
1f37b4e2e95980030258f0efece203661875155f
```

Compare this commit with the published a.git revision.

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

Locate source, tests and the preview file.

## Expected result

In Explorer open Order.java. Read RoundingMode.DOWN and compare HEAD with the instructor’s recorded commit.

## If it fails

A Running workspace without source needs clone logs and repository access checks.

[← Lab 01 · Open your first workspace](../../README.md) · [→ 1.2 · Resume the original entry](../02-resume-the-original-entry/README.md)
