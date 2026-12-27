# 5.2 · 停止并恢复

[Lab 05 · 恢复工作](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和存储管理员

![编辑器 → 个人卷 → NFS](../../diagram-zh.svg)

选择 Workspaces → Actions → Stop Workspace。等待 Stopped，在原行点 Open。用独立临时副本的可丢弃标记做对照。

![选中原工作区的 Stop Workspace。](../../../visuals/screens/stop-menu.png)

选中原工作区的 Stop Workspace。

![Workspaces → Actions → Stop Workspace → Stopped](../../../visuals/screens/stopped.png)

实机局部 · Workspaces → Actions → Stop Workspace → Stopped

**课件第 50 页 · 停止计算，保留个人卷**

![停止计算，保留个人卷](../../../visuals/slides/zh/50.jpg)

```bash
sha256sum .resume-marker
```

**示例输出**

```text
3af87dbcbaae7aaf468dd558175e079916981dc003cbbbb9f11b7e52b5d772b3  .resume-marker
```

与停机前的哈希值逐位比较。

```bash
git status --short
```

**示例输出**

```text
?? .resume-marker
```

确认标记文件仍在。

问号表示文件未被 Git 跟踪。临时工作区可能显示 No such file or directory。

## 成功标志

持久卷核对哈希。临时工作区如实记录文件是否还在。

## 异常处理

恢复慢时检查权限事件和 /checode、/projects，不要删除卷。

[← 5.1 · 保存工作](../01-preserve-the-work/README.zh-CN.md) · [→ 5.3 · 测量实际就绪](../03-measure-actual-readiness/README.zh-CN.md)
