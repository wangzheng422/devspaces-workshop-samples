# Lab 07 · 控制团队访问

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 用 Python 复算](../lab-06-python-notebook/README.zh-CN.md) · [审核 AI 修改 →](../lab-08-ai-assisted-development/README.zh-CN.md)

管理员和两个账号 · [Lab 03](../lab-03-enterprise-environment/README.zh-CN.md)

用两个合成账号核对各自项目。管理员用模拟身份检查指定教学对象。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [7.1 · 区分身份和授权](steps/01-differentiate-identity-and-permissions/README.zh-CN.md) — 临时绑定只允许读取指定对象。删除绑定后重新读取，预期 Forbidden。

- [7.1a · 准备订单服务与对照](../integrations/orders/README.zh-CN.md) — 用授信证书链检查 HTTPS 结果，再从团队项目发起请求。

- [7.2 · 隔离订单接口](steps/02-isolate-the-order-api/README.zh-CN.md) — 固定 Pod，每次新建连接。B 组不能访问订单服务，但依赖镜像服务仍可达。

- [7.3 · 检查存储预算](steps/03-check-the-storage-budget/README.zh-CN.md) — 在个人项目预演超额卷请求，检查拒绝原因。不会创建新卷。

## 配套文件

- [check.sh](check.sh)
- [closed-api.yaml](closed-api.yaml)
- [over-budget.yaml](over-budget.yaml)
- [permissions.sh](permissions.sh)
- [quota.yaml.in](quota.yaml.in)
- [team.yaml.in](team.yaml.in)

[核对最终状态](final-state/README.zh-CN.md)
