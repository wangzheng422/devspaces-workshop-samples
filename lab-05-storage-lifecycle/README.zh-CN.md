# Lab 05 · 恢复工作

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 修复一分钱误差](../lab-04-java-development/README.zh-CN.md) · [用 Python 复算 →](../lab-06-python-notebook/README.zh-CN.md)

开发者和存储管理员 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

使用个人持久工作区，在项目中写入标记，并在工作区之外保存哈希。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [5.1 · 保存工作](steps/01-preserve-the-work/README.zh-CN.md) — 保存标记。另存哈希值，并记录工作区、Pod 和 PVC 的 UID。

- [5.2 · 停止并恢复](steps/02-stop-and-recover/README.zh-CN.md) — 点原条目的操作菜单，选择 Stop Workspace。确认 Stopped 和原 PVC 仍在。

- [5.3 · 测量实际就绪](steps/03-measure-actual-readiness/README.zh-CN.md) — 原行 Open，核对哈希值。若停在 Init，检查卷权限处理事件。

## 配套文件

- [inspect.sh](inspect.sh)
- [marker.sh](marker.sh)

[核对最终状态](final-state/README.zh-CN.md)
