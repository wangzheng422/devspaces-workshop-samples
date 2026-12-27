# Lab 00 · 准备独立课堂

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [打开第一个工作区 →](../lab-01-first-workspace/README.zh-CN.md)

平台管理员 · 独立 OpenShift 和获授权的管理员

在已登录的管理机核对 API 地址、基础版本和存储类，确认属于独立实验集群。

![本章在系统中的位置](overview-zh.svg)

[Keycloak](../integrations/keycloak/README.zh-CN.md)

## 按顺序操作

1. [检查平台](steps/01-check-the-platform/README.zh-CN.md) — 版本状态完成，没有降级的组件，目标存储类存在。

2. [安装开发平台](steps/02-install-the-platform/README.zh-CN.md) — 核对 Red Hat stable 当前 Dev Spaces、安装计划内实际 DWO 版本和 Pipelines 1.25.0。每次批准后重新执行 make install，直到显示 A 和 B 仓库。

3. [核对服务入口](steps/03-verify-the-service-route/README.zh-CN.md) — 平台为 Active，Git 提交匹配。分别记录浏览器和 Git 地址。

## 配套文件

- [checluster.yaml](checluster.yaml)

[核对最终状态](final-state/README.zh-CN.md)
