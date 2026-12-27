# 0.1 · 检查平台

[Lab 00 · 准备独立课堂](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

平台管理员

![平台管理员 → OpenShift → Dev Spaces](../../diagram-zh.svg)

在已登录的管理机核对 API 地址、基础版本和存储类，确认属于独立实验集群。

```bash
oc whoami --show-server
```

**示例输出**

```text
https://api.ws.example.invalid:6443
```

必须与管理员发放的 API 地址完全一致。

```bash
oc get clusterversion
```

**示例输出**

```text
NAME      VERSION   AVAILABLE   PROGRESSING   SINCE   STATUS
version   4.22.27   True        False         20m     Cluster version is 4.22.27
```

确认目标版本已完成更新。

```bash
oc get co
```

**示例输出**

```text
NAME             VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE
authentication   4.22.27   True        False         False      13m
console          4.22.27   True        False         False      12m
```

等待 Available=True、Progressing=False、Degraded=False。

这里只展示两行。检查实际列表里的每个 Operator。

```bash
oc get sc
```

**示例输出**

```text
NAME                PROVISIONER      RECLAIMPOLICY   VOLUMEBINDINGMODE   ALLOWVOLUMEEXPANSION   AGE
nfs-csi (default)   nfs.csi.k8s.io   Retain          Immediate           true                   15m
```

将实际默认类名用于 STORAGE_CLASS。

**课件第 3 页 · 先核对这套平台属于谁**

![先核对这套平台属于谁](../../../visuals/slides/zh/3.jpg)

## 成功标志

版本状态完成，没有降级的组件，目标存储类存在。

## 异常处理

API 不稳定时等待基础设施验收，勿在尚未完成的集群安装。

[← Lab 00 · 准备独立课堂](../../README.zh-CN.md) · [→ 0.1a · 登录课堂（可选）](../../../integrations/keycloak/README.zh-CN.md)
