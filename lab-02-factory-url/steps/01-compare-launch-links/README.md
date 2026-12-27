# 2.1 · Compare launch links

[Lab 02 · Build a launch link](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and instructor

![Factory URL → Devfile → Tools](../../diagram-en.svg)

Open the URL builder. Replace the service host. Choose python, then compare python-new. Stop the current entry before requesting another if the account allows one active workspace.

![Factory URL builder → python → python-new](../../../visuals/screens/options-en.png)

System detail · Factory URL builder → python → python-new

**Slide 12 · Choose the right entry point**

![Choose the right entry point](../../../visuals/slides/en/12.jpg)

```bash
git rev-parse HEAD
```

**Example output**

```text
b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94
```

Keep this revision fixed for comparison.

```bash
echo "$WORKSHOP_STACK"
```

**Example output**

```text
python
```

Expect python.

```bash
python3 hello.py
```

**Example output**

```text
Workshop Python: 42
```

Also check the stack variable and command.

Use the presets with a pinned GitHub commit for this exercise. Check WORKSHOP_STACK=python and the command list. Seeing 42 alone only confirms the program runs.

For a private Git service, verify devfilePath resolution independently. Inspect the actual DevWorkspace if the stack variable or command is missing.

![Pinned revision → New workspace → Compare revision and UID](../../../visuals/screens/new.png)

System detail · Pinned revision → New workspace → Compare revision and UID

**Slide 13 · Compare two workspace identities**

![Compare two workspace identities](../../../visuals/slides/en/13.jpg)

## Expected result

The Python example prints Workshop Python: 42. Compare metadata.uid across launches. Select the original Open to resume it.

## If it fails

An unflagged link can create a new entry. Check Stopped entries and the running quota.

[← Lab 02 · Build a launch link](../../README.md) · [→ 2.2 · Change the stack](../02-change-the-stack/README.md)
