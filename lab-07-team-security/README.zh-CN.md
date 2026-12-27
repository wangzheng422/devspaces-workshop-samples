# Lab 07 · 控制团队访问

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 用 Python 复算](../lab-06-python-notebook/README.zh-CN.md) · [审核 AI 修改 →](../lab-08-ai-assisted-development/README.zh-CN.md)

管理员和两个账号 · [Lab 03](../lab-03-enterprise-environment/README.zh-CN.md)

用两个合成账号核对各自项目。管理员用模拟身份检查指定教学对象。

![本章在系统中的位置](overview-zh.svg)

[合成接口](../integrations/orders/README.zh-CN.md)

## 按顺序操作

1. [区分身份和授权](steps/01-differentiate-identity-and-permissions/README.zh-CN.md) — 记录临时授权前 no、授权时 yes、移除后 no。逐次对照实际读取。

2. [隔离订单接口](steps/02-isolate-the-order-api/README.zh-CN.md) — 在同一个 Pod 比较 A → B → A 的新请求。订单成功、超时、恢复，包仓始终可用。

3. [检查存储预算](steps/03-check-the-storage-budget/README.zh-CN.md) — 30 GiB 配额下 31 GiB 申请被拒，不实际创建卷。

## 配套文件

- [check.sh](check.sh)
- [closed-api.yaml](closed-api.yaml)
- [over-budget.yaml](over-budget.yaml)
- [permissions.sh](permissions.sh)
- [quota.yaml.in](quota.yaml.in)
- [team.yaml.in](team.yaml.in)

[核对最终状态](final-state/README.zh-CN.md)
