# Lab 05 · 恢复工作

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 修复一分钱误差](../lab-04-java-development/README.zh-CN.md) · [用 Python 复算 →](../lab-06-python-notebook/README.zh-CN.md)

开发者和存储管理员 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

使用个人持久工作区，在项目中写入标记，并在工作区之外保存哈希。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

1. [保存工作](steps/01-preserve-the-work/README.zh-CN.md) — 同时记录工作区名称、DevWorkspace UID、PVC UID 和 Pod UID。

2. [停止并恢复](steps/02-stop-and-recover/README.zh-CN.md) — 持久卷核对哈希。临时工作区如实记录文件是否还在。

3. [测量实际就绪](steps/03-measure-actual-readiness/README.zh-CN.md) — 记录时间点。停止后即使 CPU 请求释放，10 GiB 的保留卷仍占用存储。

## 配套文件

- [inspect.sh](inspect.sh)
- [marker.sh](marker.sh)

[核对最终状态](final-state/README.zh-CN.md)
