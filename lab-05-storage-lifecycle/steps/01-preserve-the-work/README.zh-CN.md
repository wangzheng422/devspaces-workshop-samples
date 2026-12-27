# 5.1 · 保存工作

[Lab 05 · 恢复工作](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和存储管理员

![编辑器 → 个人卷 → NFS](../../diagram-zh.svg)

使用个人持久工作区，在项目中写入标记，并在工作区之外保存哈希。

```bash
date -u > .resume-marker
```

**示例输出**

```text
（正常静默）
```

时间是个人标记。

```bash
sha256sum .resume-marker
```

**示例输出**

```text
3af87dbcbaae7aaf468dd558175e079916981dc003cbbbb9f11b7e52b5d772b3  .resume-marker
```

在工作区外保留自己的值。

date 的结果写入文件。每次写入的哈希值会变，请保存自己的值。

![持久工作区 → .resume-marker → sha256sum](../../../visuals/screens/prepare.png)

实机局部 · 持久工作区 → .resume-marker → sha256sum

**课件第 49 页 · 保存一个可核对的标记**

![保存一个可核对的标记](../../../visuals/slides/zh/49.jpg)

## 成功标志

同时记录工作区名称、DevWorkspace UID、PVC UID 和 Pod UID。

## 异常处理

先保留 Git 备份，切勿用唯一副本测试数据丢失。

[← Lab 05 · 恢复工作](../../README.zh-CN.md) · [→ 5.2 · 停止并恢复](../02-stop-and-recover/README.zh-CN.md)
