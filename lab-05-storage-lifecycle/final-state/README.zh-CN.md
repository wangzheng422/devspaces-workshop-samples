# 最终状态 · Lab 05 · 恢复工作

[← Lab 05 · 恢复工作](../README.zh-CN.md) · [English](README.md)

## 预期检查

- 同时记录工作区名称、DevWorkspace UID、PVC UID 和 Pod UID。
- 持久卷核对哈希。临时工作区如实记录文件是否还在。
- 记录时间点。停止后即使 CPU 请求释放，10 GiB 的保留卷仍占用存储。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
