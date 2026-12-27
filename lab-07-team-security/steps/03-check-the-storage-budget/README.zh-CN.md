# 7.3 · 检查存储预算

[Lab 07 · 控制团队访问](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和两个账号

![工作区 → 出口策略 → 订单接口](../../diagram-zh.svg)

核对专属实验配额模板后，请管理员在服务端预演样例卷申请。

先将 PROJECT 设为本次分配的专用项目。如果 ds07-project 已存在，跳过创建步骤，直接检查它的配额。

在平台管理员终端先确认 PROJECT 是专用个人项目。先做服务端预演，再按审阅过的模板创建，随后预演下方的卷请求。若存在同名对象，立即停止并核对归属。

```bash
oc get ns "$PROJECT"
```

**示例输出**

```text
NAME              STATUS   AGE
lab06-devspaces   Active   20m
```

```bash
sed "s/WORKSPACE_NAMESPACE/$PROJECT/g" lab-07-team-security/quota.yaml.in > .workshop/quota.yaml
```

**示例输出**

```text
（正常静默）
```

确认项目和限制。

```bash
oc create --dry-run=server -f .workshop/quota.yaml
```

**示例输出**

```text
clusterresourcequota.quota.openshift.io/ds07-team-a created (server dry run)
limitrange/ds07-limits created (server dry run)
resourcequota/ds07-project created (server dry run)
```

先检查三项预演结果。

```bash
oc create -f .workshop/quota.yaml
```

**示例输出 · 实测节选**

```text
clusterresourcequota.quota.openshift.io/ds07-team-a created
limitrange/ds07-limits created
resourcequota/ds07-project created
```

不得覆盖现有策略。

```bash
oc -n "$PROJECT" get quota ds07-project
```

**示例输出 · 实测节选**

```text
NAME           REQUEST                                                                                                         LIMIT   AGE
ds07-project   persistentvolumeclaims: 1/3, requests.cpu: 1080m/5, requests.memory: 2368Mi/12Gi, requests.storage: 10Gi/30Gi           5s
```

确认个人上限为 30Gi。

```bash
oc -n "$PROJECT" get quota
```

**示例输出**

```text
NAME           AGE   REQUEST
ds07-project   1m    requests.storage: 10Gi/30Gi
```

```bash
oc -n "$PROJECT" create --dry-run=server -f lab-07-team-security/over-budget.yaml
```

**示例输出**

```text
Error from server (Forbidden): error when creating "lab-07-team-security/over-budget.yaml": persistentvolumeclaims "classroom-quota-check" is forbidden: exceeded quota: ds07-project, requested: requests.storage=31Gi, used: requests.storage=10Gi, limited: requests.storage=30Gi
```

**课件第 59 页 · 先预演超额请求**

![先预演超额请求](../../../visuals/slides/zh/59.jpg)

## 成功标志

30 GiB 配额下 31 GiB 申请被拒，不实际创建卷。

## 异常处理

缺少存储类或权限不足不能算配额拒绝，要看具体原因。

[← 7.2 · 隔离订单接口](../02-isolate-the-order-api/README.zh-CN.md) · [→ 最终状态 · Lab 07 · 控制团队访问](../../final-state/README.zh-CN.md)
