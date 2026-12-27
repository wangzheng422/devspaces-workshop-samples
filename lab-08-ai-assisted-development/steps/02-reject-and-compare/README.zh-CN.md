# 8.2 · 拒绝并核对

[Lab 08 · 审核 AI 修改](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和独立审核人

![模型 → 审核人 → 独立测试](../../diagram-zh.svg)

在独立干净副本出现 Permission required 时选择 Reject，退出后核对真实文件。

![Permission required → Reject → 核对文件](../../../visuals/screens/request.png)

实机局部 · Permission required → Reject → 核对文件

**课件第 63 页 · 拒绝请求，验证文件未变**

![拒绝请求，验证文件未变](../../../visuals/slides/zh/63.jpg)

```bash
git diff --exit-code HEAD -- Order.java OrderTest.java Preview.java test.sh
```

**示例输出**

```text
（正常静默）
```

立即读取退出码。

```bash
printf 'diff exit=%s\n' "$?"
```

**示例输出**

```text
diff exit=0
```

零表示这四份文件相对 HEAD 无变化。

```bash
git status --short && echo 'status checked'
```

**示例输出**

```text
status checked
```

两条 Git 命令在无差异时都静默。没有 diff 和文件路径，且退出码为 0，才符合预期。

## 成功标志

两个检查均无变化。拒绝一次请求不会撤销之前已接受的修改。

## 异常处理

客户端提示只约束当前工具，平台权限和网络策略仍要独立实施。

[← 8.1a · 用 OpenCode 提交候选](../../../integrations/opencode/README.zh-CN.md) · [→ 8.3 · 在工作区外独立验证](../03-verify-outside-the-workspace/README.zh-CN.md)
