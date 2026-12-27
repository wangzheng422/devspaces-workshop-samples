# 8.2 · Reject and compare

[Lab 08 · Review AI changes](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and independent reviewer

![Model → Reviewer → Independent CI](../../diagram-en.svg)

On a separate clean copy select Reject when Permission required is visible, exit and compare every file to HEAD.

![Permission required → Reject → compare files](../../../visuals/screens/request.png)

System detail · Permission required → Reject → compare files

**Slide 63 · Reject a request and verify the files**

![Reject a request and verify the files](../../../visuals/slides/en/63.jpg)

```bash
git diff --exit-code HEAD -- Order.java OrderTest.java Preview.java test.sh
```

**Example output**

```text
(no output on success)
```

Read the exit status immediately.

```bash
printf 'diff exit=%s\n' "$?"
```

**Example output**

```text
diff exit=0
```

Zero confirms all four files match HEAD.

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

[← 8.1a · Propose a change with OpenCode](../../../integrations/opencode/README.md) · [→ 8.3 · Verify outside the workspace](../03-verify-outside-the-workspace/README.md)
