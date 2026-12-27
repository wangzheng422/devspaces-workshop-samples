# 9.2 · 测量一人与十人

[Lab 09 · 测算试点容量](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

讲师和平台负责人

![管理员 → 资源请求 → 试点规划](../../diagram-zh.svg)

用已经运行的个人工作区，测量浏览器请求到源码可见。另行在一个和十个工作区编译相同的已审核版本。

```bash
oc adm top nodes
```

**示例输出 · V8 实测节选**

```text
NAME           CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
master-01-ws   15516m       24%      27271Mi         10%
```

```bash
oc adm top pods -n openshift-devspaces
```

**示例输出 · V8 实测节选**

```text
NAME                                   CPU(cores)   MEMORY(bytes)
che-gateway-6c79856974-6t6g6           62m          145Mi
devspaces-5f6f8d747c-tmv2j             115m         862Mi
devspaces-dashboard-84555fbcc6-pb2tp   83m          137Mi
plugin-registry-cddc7b7dd-htb94        4m           1047Mi
```

```bash
oc get dw -A -o custom-columns='NAMESPACE:.metadata.namespace,NAME:.metadata.name,PHASE:.status.phase'
```

**示例输出 · 教学示例，节选**

```text
NAMESPACE         NAME     PHASE
lab03-devspaces   a-8gd0   Running
lab04-devspaces   a-d3fg   Running
lab09-devspaces   a-1nls   Running
```

只在专用课堂管理机执行。先让 lab01 启动 A，再让 lab02 到 lab10 分别启动同一提交，均需使用本轮发布的工具镜像。账号数字对应 lab01-devspaces 到 lab10-devspaces。每档各执行一次，输出目录须为新目录。

```bash
python3 lab-09-capacity-planning/bench.py .workshop/one 1
```

**示例输出 · V8 实测节选**

```text
{"round": 1, "ready": 1, "requested": 1, "overlap": 1, "passed": 1, "profiles": ["1030m"], "p50": 0.55, "p95": 0.55}
```

等十个工作区就绪后再运行下一条。账号编号按现场分配替换。

```bash
python3 lab-09-capacity-planning/bench.py .workshop/ten 1 2 3 4 5 6 7 8 9 10
```

**示例输出 · V8 实测节选**

```text
{"round": 1, "ready": 10, "requested": 10, "overlap": 10, "passed": 10, "profiles": ["1030m"], "p50": 0.583, "p95": 0.694}
```

查看两份 01.json。passed 是通过编译测试的人数，overlap 是编译重叠峰值。十人开始不等于十人同时编译。

## 成功标志

分开报告成功数、范围、中位数、实际重叠、限流和缺失样本。

## 异常处理

固定网络和缓存条件，缺失值不按零处理。

[估算调度请求](../01-estimate-scheduling-requests/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
