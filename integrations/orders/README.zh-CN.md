# 合成订单业务接口

[英文](README.md) · [Workshop](../../README.zh-CN.md) · [Lab 07](../../lab-07-team-security/README.zh-CN.md)

课堂管理员在辅助机上创建只读订单接口。依赖课堂签发机构和 Lab 03 镜像服务。验证之前先核对唯一命名空间 lab07-devspaces 及其运行工作区。

```bash
bash integrations/orders/install.sh
```

**示例输出 · 格式示例，按实际结果核对**

```text
order.crt: OK
DS-07 130.01
```

管理员审阅 AdminNetworkPolicy 的目标和优先级。只用隔离的教学项目，运行前后检查原标签。脚本先确认对照服务可达，再在同一个 Pod 中做 A、B、A 对照。

```bash
bash integrations/orders/verify.sh
```

**示例输出 · 格式示例，按实际结果核对**

```text
ok
Allowed DS-07 130.01
ok
B blocked, curl 28
ok
Allowed DS-07 130.01
```

如果拒绝时包仓也失败，先检查 DNS 和服务。保留对照服务用于沙箱验证。全部结束后确认集群身份再执行 cleanup.sh。

## 可检查的源文件

[cleanup.sh](cleanup.sh) · [install.sh](install.sh) · [office-db.py](office-db.py) · [verify.sh](verify.sh)
