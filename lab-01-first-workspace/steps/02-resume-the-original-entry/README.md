# 1.2 · Resume the original entry

[Lab 01 · Open your first workspace](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

![Browser → Dev Spaces → Workspace](../../diagram-en.svg)

Record Name and Project(s) under Workspaces. Close the editor tab, then click Open on the same row. Run in Terminal → New Terminal.

```bash
git status --short && echo 'status checked'
```

**Example output**

```text
status checked
```

A clean checkout prints no paths. Modified paths appear before the message.

```bash
java -version
```

**Example output · illustrative excerpt**

```text
openjdk version "17.0.20" 2026-07-21 LTS
```

```bash
command -v copilot || echo 'Copilot CLI not on PATH'
```

**Example output**

```text
Copilot CLI not on PATH
```

The baseline may lack this CLI. On the enterprise image the example path is /usr/local/bin/copilot.

## Expected result

Record installed tools. The baseline may lack Copilot. Reopening does not apply a new default image.

## If it fails

Use the original identity. Check the workspace UID before creating a duplicate.

[Import a repository](../01-import-a-repository/README.md) · [Final state](../../final-state/README.md)
