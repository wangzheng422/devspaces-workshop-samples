# 5.3 · 测量实际就绪

[Lab 05 · 恢复工作](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和存储管理员

若 Pod 停在 Init，查看 VolumePermissionChangeInProgress 事件以及 PVC、Pod 的 UID。卷权限处理可能持续数分钟。保留起止时间，不要重建工作区或修改共享卷权限。

![编辑器 → 个人卷 → NFS](../../diagram-zh.svg)

项目管理员核查事件，平台管理员查看闲停设置。分开测量 Open、Ready、正文、终端和预览。

```bash
oc get pvc,pod -o custom-columns='NAME:.metadata.name,UID:.metadata.uid,PHASE:.status.phase'
```

**示例输出**

```text
NAME                                         UID                                    PHASE
claim-devworkspace                           778129b9-a2f5-4621-9d85-a88f29bdd6ac   Bound
workspacef2cf020b8041426c-7978c66d84-lxs8d   d8d15fcf-248c-42c4-b58e-aeb32591ae46   Running
```

```bash
oc get events --sort-by=.lastTimestamp
```

**示例输出 · 教学示例，节选**

```text
LAST SEEN   TYPE      REASON                             OBJECT
10s         Warning   VolumePermissionChangeInProgress   pod/workspacef2cf020b8041426c-7978c66d84-7hl7j
```

这是另一轮重开时的事件。没有这条告警也可能正常。

```bash
oc -n openshift-devspaces get checluster devspaces -o jsonpath='{.spec.devEnvironments.secondsOfInactivityBeforeIdling}'
```

**示例输出**

```text
1800
```

单位为秒，即 30 分钟。

## 成功标志

记录时间点。停止后即使 CPU 请求释放，10 GiB 的保留卷仍占用存储。

## 异常处理

核对配额和存储类，验证闲停时关闭其他活跃会话。

[停止并恢复](../02-stop-and-recover/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
