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

```bash
echo "$WORKSHOP_STACK"
```

**Example output**

```text
nodejs
```

```bash
node hello.js
```

**Example output**

```text
Workshop Node.js: 42
```

## Expected result

The same HEAD now selects nodejs and prints Workshop Node.js: 42. Compare components[].container.env and commands[].exec.commandLine.

## If it fails

Check exact path and case, then open a new entry.

[Compare launch links](../01-compare-launch-links/README.md) · [Inspect overrides](../03-inspect-overrides/README.md) · [Final state](../../final-state/README.md)
