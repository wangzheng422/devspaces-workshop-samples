# 最终状态 · Lab 07 · 控制团队访问

[← Lab 07 · 控制团队访问](../README.zh-CN.md) · [English](README.md)

## 预期检查

- 记录临时授权前 no、授权时 yes、移除后 no。逐次对照实际读取。
- 在同一个 Pod 比较 A → B → A 的新请求。订单成功、超时、恢复，包仓始终可用。
- 30 GiB 配额下 31 GiB 申请被拒，不实际创建卷。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
