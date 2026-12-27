# 1.2 · Resume the original entry

[Lab 01 · Open your first workspace](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

![Browser → Dev Spaces → Workspace](../../diagram-en.svg)

Record Name and Project(s) under Workspaces. Close the editor tab, then click Open on the same row. Run in Terminal → New Terminal.

![Workspaces → Workspace name → Open](../../../visuals/screens/dashboard.png)

System detail · Workspaces → Workspace name → Open

**Slide 10 · Resume the original workspace**

![Resume the original workspace](../../../visuals/slides/en/10.jpg)

```bash
git status --short && echo 'status checked'
```

**Example output**

```text
status checked
```

Check for changes before the confirmation line.

A clean checkout prints no paths. Modified paths appear before the message.

```bash
java -version
```

**Example output**

```text
openjdk version "17.0.20" 2026-07-21 LTS
```

Check the runtime in the container.

```bash
command -v copilot || echo 'Copilot CLI not on PATH'
```

**Example output**

```text
Copilot CLI not on PATH
```

Copilot can be absent from the baseline.

The baseline may lack this CLI. On the enterprise image the example path is /usr/local/bin/copilot.

![Explorer → a → Order.java → Terminal](../../../visuals/screens/editor.png)

System detail · Explorer → a → Order.java → Terminal

**Slide 9 · Inspect the source and the toolchain**

![Inspect the source and the toolchain](../../../visuals/slides/en/9.jpg)

## Expected result

Record installed tools. The baseline may lack Copilot. Reopening does not apply a new default image.

## If it fails

Use the original identity. Check the workspace UID before creating a duplicate.

[← 1.1 · Import a repository](../01-import-a-repository/README.md) · [→ Final state · Lab 01 · Open your first workspace](../../final-state/README.md)
