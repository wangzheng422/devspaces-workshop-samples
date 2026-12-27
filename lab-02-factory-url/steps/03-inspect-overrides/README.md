# 2.3 · Inspect overrides

[Lab 02 · Build a launch link](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and instructor

![Factory URL → Devfile → Tools](../../diagram-en.svg)

Use default and temporary to inspect storage. Compare resources-base and resources with the same Raw definition. Separately inspect raw-editor, remotes and opencode under instructor control.

```bash
oc get dw -o custom-columns='NAME:.metadata.name,STORAGE:.spec.template.attributes.controller\.devfile\.io/storage-type'
```

**Example output**

```text
NAME              STORAGE
workshop-python   ephemeral
```

Check storage before stopping.

```bash
oc get pod -o custom-columns='NAME:.metadata.name,LIMITS:.spec.containers[*].resources.limits'
```

**Example output**

```text
NAME                                         LIMITS
workspacee6e357663abc40a5-7978c66d84-7hl7j   map[cpu:3 memory:6Gi],map[memory:256Mi]
```

Use the effective values on the container.

The second example uses the enterprise tools image. Check the actual project and container names.

**Slide 15 · Read the effective settings**

![Read the effective settings](../../../visuals/slides/en/15.jpg)

## Expected result

Check storage-type, actual limits and imageID.

## If it fails

Do not infer a checkout from Running. HEAD as a branch broke the remotes example. Verify git remote -v and the revision.

[← 2.2 · Change the stack](../02-change-the-stack/README.md) · [→ Final state · Lab 02 · Build a launch link](../../final-state/README.md)
