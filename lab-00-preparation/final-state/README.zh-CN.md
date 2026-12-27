# 最终状态 · Lab 00 · 准备独立课堂

[← Lab 00 · 准备独立课堂](../README.zh-CN.md) · [English](README.md)

## 预期检查

- 版本状态完成，没有降级的组件，目标存储类存在。
- 核对 Red Hat stable 当前 Dev Spaces、安装计划内实际 DWO 版本和 Pipelines 1.25.0。每次批准后重新执行 make install，直到显示 A 和 B 仓库。
- 平台为 Active，Git 提交匹配。分别记录浏览器和 Git 地址。

## 历史观察 · 仅 V7

OpenShift 4.22.22 · Dev Spaces 3.29.1 · DevWorkspace Operator 1.1.1 · Pipelines 1.25.0

## V8 实测

恢复后完成 10 项空白检查。Dev Spaces 3.29.1、DWO 1.1.1 和 Pipelines 1.25.0 均安装成功。先等控制器续约。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
