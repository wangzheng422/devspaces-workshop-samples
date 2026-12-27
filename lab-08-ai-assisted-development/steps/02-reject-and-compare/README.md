# 8.2 · Reject and compare

[Lab 08 · Review AI changes](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and independent reviewer

![Model → Reviewer → Independent CI](../../diagram-en.svg)

On a separate clean copy select Reject when Permission required is visible, exit and compare every file to HEAD.

```bash
git diff --exit-code HEAD -- Order.java OrderTest.java Preview.java test.sh
printf 'diff exit=%s\n' "$?"
```

**Example output**

```text
diff exit=0
```

```bash
git status --short && echo 'status checked'
```

**Example output**

```text
status checked
```

With no changes Git prints neither a diff nor file paths. Check exit code 0 as well.

## Expected result

Both checks have no changes. A refused request cannot roll back an earlier accepted change.

## If it fails

Client prompts constrain only that client. Keep role and network policy outside user control.

[Limit a proposed change](../01-limit-a-proposed-change/README.md) · [Verify outside the workspace](../03-verify-outside-the-workspace/README.md) · [Final state](../../final-state/README.md)
