# 2.2 · Change the stack

[Lab 02 · Build a launch link](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and instructor

![Factory URL → Devfile → Tools](../../diagram-en.svg)

Select the nodejs preset. Compare devfiles/python.yaml with devfiles/nodejs.yaml at the same GitHub commit. Change only the path. Inspect the variable and output in the tools terminal.

```bash
git rev-parse HEAD
```

**Example output**

```text
b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94
```

Match the Python revision.

```bash
echo "$WORKSHOP_STACK"
```

**Example output**

```text
nodejs
```

Expect nodejs.

```bash
node hello.js
```

**Example output**

```text
Workshop Node.js: 42
```

The output is still 42 but the runtime changed.

![devfilePath → devfiles/nodejs.yaml](../../../visuals/screens/stack.png)

System detail · devfilePath → devfiles/nodejs.yaml

**Slide 14 · Check the selected Devfile**

![Check the selected Devfile](../../../visuals/slides/en/14.jpg)

## Expected result

The same HEAD now selects nodejs and prints Workshop Node.js: 42. Compare components[].container.env and commands[].exec.commandLine.

## If it fails

Check exact path and case, then open a new entry.

[← 2.1 · Compare launch links](../01-compare-launch-links/README.md) · [→ 2.3 · Inspect overrides](../03-inspect-overrides/README.md)
