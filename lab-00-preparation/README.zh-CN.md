# Lab 00 · 准备独立课堂

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [打开第一个工作区 →](../lab-01-first-workspace/README.zh-CN.md)

平台管理员 · 独立 OpenShift 和获授权的管理员

在已登录的管理机核对 API 地址、基础版本和存储类，确认属于独立实验集群。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [0.1 · 检查平台](steps/01-check-the-platform/README.zh-CN.md) — 在专用集群安装。先确认只有一个 Ready 节点，控制器已续约，课堂订阅不存在。

- [0.1a · 登录课堂（可选）](../integrations/keycloak/README.zh-CN.md) — 有企业身份源时复用已有登录。独立课堂保留备用管理员入口。

- [0.2 · 安装开发平台](steps/02-install-the-platform/README.zh-CN.md) — 展开安装计划，只批准目标版本。已有 CSV 正在启动时，保留下一版升级计划。

- [0.3 · 核对服务入口](steps/03-verify-the-service-route/README.zh-CN.md) — 管理账号和开发账号分开登录。打开 Dashboard 前核对服务的实际入口和版本。

## 配套文件

- [checluster.yaml](checluster.yaml)

[核对最终状态](final-state/README.zh-CN.md)
