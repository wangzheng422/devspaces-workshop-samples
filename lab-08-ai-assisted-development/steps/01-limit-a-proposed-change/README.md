# 8.1 · Limit a proposed change

[Lab 08 · Review AI changes](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and independent reviewer

![Model → Reviewer → Independent CI](../../diagram-en.svg)

In a disposable copy inspect the supplied OpenCode client policy. Use an approved provider and synthetic inputs only. Ask for one rounding change without editing any test.

```bash
git status --short && echo 'status checked'
```

**Example output**

```text
status checked
```

Only the confirmation appears on a clean checkout. Review any file paths first.

```bash
sha256sum Order.java OrderTest.java
```

**Example output · observed excerpt**

```text
a9a372dd4885b8f6aa33c2c3d989313cc4aad9f62d53b229640aeca6eb2f08cd  Order.java
e5e9302969ddf4ffd0a62d6bea34b0de51a80daca6fe9e04671bb57feb55ad8c  OrderTest.java
```

Keep the original hashes for comparison.

**Slide 61 · Limit the assistant to a disposable copy**

![Limit the assistant to a disposable copy](../../../visuals/slides/en/61.jpg)

## Expected result

Inspect the real diff and verify the account can refuse the write. Model output may vary.

## If it fails

If the assistant requests more files, stop and name the two approved files explicitly.

[← Lab 08 · Review AI changes](../../README.md) · [→ 8.1a · Propose a change with OpenCode](../../../integrations/opencode/README.md)
