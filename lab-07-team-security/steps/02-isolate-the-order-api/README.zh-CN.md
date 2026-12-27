# 7.2 · 隔离订单接口

[Lab 07 · 控制团队访问](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和两个账号

![工作区 → 出口策略 → 订单接口](../../diagram-zh.svg)

仅限专用项目。和网络管理员审阅策略模板，替换为获批合成端点的网段。两个团队均应能访问依赖服务。

```bash
oc get adminnetworkpolicy
```

**示例输出 · 教学示例，节选**

```text
NAME                       AGE
ds07-restrict-team-b       2m
ds07-block-synthetic-api   2m
```

```bash
oc get ns -L ds07-team
```

**示例输出 · 教学示例，节选**

```text
NAME              STATUS   AGE   DS07-TEAM
lab07-devspaces   Active   12m   b
```

**V8 连通性实测 · 按 A、B、A 顺序，使用同一个 Pod**

```text
ok
ok
Allowed DS-07 130.01
ok
B blocked, curl 28
ok
Allowed DS-07 130.01
```

## 成功标志

在同一个 Pod 比较 A → B → A 的新请求。订单成功、超时、恢复，包仓始终可用。

## 异常处理

超时本身不能证明隔离。核对客户端、DNS、后端健康和规则状态。

[区分身份和授权](../01-differentiate-identity-and-permissions/README.zh-CN.md) · [检查存储预算](../03-check-the-storage-budget/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
