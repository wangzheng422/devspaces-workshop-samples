# 9.2 · 测量一人与十人

[Lab 09 · 测算试点容量](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

讲师和平台负责人

![管理员 → 资源请求 → 试点规划](../../diagram-zh.svg)

用已经运行的个人工作区，测量浏览器请求到源码可见。另行在一个和十个工作区编译相同的已审核版本。

```bash
oc adm top nodes
```

**示例输出 · 实测节选**

```text
NAME           CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
master-01-ws   2409m        3%       32634Mi         12%
```

瞬时用量与调度请求分开。

```bash
oc adm top pods -n openshift-devspaces
```

**示例输出 · 实测节选**

```text
NAME                                   CPU(cores)   MEMORY(bytes)
che-gateway-66467cdfb-cnqmw            50m          150Mi
devspaces-7cc8ccc7-ngfhg               6m           739Mi
devspaces-dashboard-7c6cc44f74-k5rlx   1m           132Mi
openvsx-database-c86689488-njvzq       2m           55Mi
openvsx-server-557794b6cc-xws8x        2m           542Mi
```

瞬时用量与调度请求分开。

```bash
oc get dw -A -o custom-columns='NAMESPACE:.metadata.namespace,NAME:.metadata.name,PHASE:.status.phase'
```

**示例输出**

```text
NAMESPACE         NAME     PHASE
lab03-devspaces   a-8gd0   Running
lab04-devspaces   a-d3fg   Running
lab09-devspaces   a-1nls   Running
```

只在专用课堂管理机执行。先让 lab01 启动 A，再让 lab02 到 lab10 分别启动同一提交，均需使用当前发布的工具镜像。账号数字对应 lab01-devspaces 到 lab10-devspaces。每档各执行一次，输出目录须为新目录。

```bash
python3 lab-09-capacity-planning/active-seats.py --users 1
```

**示例输出 · 实测节选**

```text
{"round": 1, "ready": 1, "requested": 1, "overlap": 1, "passed": 1, "profiles": ["1030m"], "p50": 0.417, "p95": 0.417}
```

核对真实重叠峰值与成功数。

等十个工作区就绪后再运行下一条。账号编号按现场分配替换。

```bash
python3 lab-09-capacity-planning/active-seats.py --users 10
```

**示例输出 · 实测节选**

```text
{"round": 1, "ready": 10, "requested": 10, "overlap": 10, "passed": 10, "profiles": ["1030m"], "p50": 0.475, "p95": 0.501}
```

核对真实重叠峰值与成功数。

查看两份 01.json。passed 是通过编译测试的人数，overlap 是编译重叠峰值。十人开始不等于十人同时编译。

**课件第 68 页 · 把观看、登录和编译分开计数**

![把观看、登录和编译分开计数](../../../visuals/slides/zh/68.jpg)

**课件第 70 页 · 迁移前选定项目和责任人**

![迁移前选定项目和责任人](../../../visuals/slides/zh/70.jpg)

## 成功标志

分开报告成功数、范围、中位数、实际重叠、限流和缺失样本。

## 异常处理

固定网络和缓存条件，缺失值不按零处理。

[估算调度请求](../01-estimate-scheduling-requests/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)

单节点合成订单参考值：打开已运行工作区到源码可见，一人 8.14 秒，十人中位数 19.20 秒。十次编译均通过，实测重叠峰值为十。不要据此推算 300 人并发。

[← 9.1 · 估算调度请求](../01-estimate-scheduling-requests/README.zh-CN.md) · [→ 最终状态 · Lab 09 · 测算试点容量](../../final-state/README.zh-CN.md)
